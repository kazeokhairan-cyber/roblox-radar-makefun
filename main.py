"""Undervisited Radar: rank the Roblox games most likely to pass 100,000 visits
within 30 days, among those under 25,000 visits at the snapshot.

Method (fitted on the kit's 12 practice snapshots):
- A game's staying power shows in consistent exponential growth of its daily
  visits across the whole 14 days, not in a one-day spike: require a log-linear
  fit with R^2 >= 0.8, positive growth in both halves of the window, and no
  spike more than 2x the recent level. Games averaging under 5 minutes per
  session are skipped: short sessions mean drive-by visits, not staying power.
- Project the next 30 days from the median of the last 3 nonzero days at the
  fitted daily log-growth rate (capped at 0.25/day), scaled by a persistence
  factor from the favorites share (favorites/visits), which the practice data
  shows predicts whether growth keeps going. Rank by projected total visits;
  keep only games projected to reach at least 80,000.
- Week kind comes from the platform itself: the median log-growth of the
  established games (>= 25,000 visits). When it is below -0.017/day the whole
  platform is shrinking and nothing breaks out, so answer with an empty list
  (worth 1 point on such a week, while any pick scores 0). Otherwise cap the
  list at 10 picks in a viral week, 7 in a normal week, 2 in a quiet week,
  because extra wrong picks dilute the score when few games break out.

Reads every *.in file in MAKEFUN_INPUT_DIR (default /input) and writes the
same-named *.out file with {"ranked": [...]} into MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only.
"""
import json
import math
import os
import statistics

GATE = -0.017          # platform log-growth/day below this -> empty list
VIRAL = 0.02           # platform log-growth/day at/above this -> viral week
NORMAL = -0.005        # at/above this -> normal week, else quiet week
R2_MIN = 0.8           # log-linear fit quality required
RE_MIN = 0.02          # log-growth/day required in the first half
RL_MIN = 0.02          # log-growth/day required in the second half
SPIKE_MAX = 2.0        # max daily / recent level allowed
R_CAP = 0.25           # fitted daily log-growth capped here (practice sweep:
                       # 0.12 under-projected the fastest steady growers and
                       # ranked them too low; the gain saturates at 0.25)
SESS_MIN = 5.0         # minimum average session length (minutes): under 5 min
                       # a game's visits are drive-by clicks, not staying power
TOTAL_MIN = 80000      # projected total visits required to pick a game
MAX_PICKS = {"viral": 10, "normal": 7, "quiet": 2}


def logfit(xs, ys):
    """Least-squares slope and R^2 of ys against xs; (0.0, 0.0) if < 2 points."""
    if len(xs) < 2:
        return 0.0, 0.0
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    den = sum((x - mx) ** 2 for x in xs)
    if den == 0:
        return 0.0, 0.0
    r = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den
    ss_tot = sum((y - my) ** 2 for y in ys)
    ss_res = sum((y - (my + r * (x - mx))) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0
    return r, r2


def platform_slope(games):
    """Median daily log-growth of the established games (>= 25,000 visits)."""
    slopes = []
    for pool in ([g for g in games if g["visits"] >= 25000], games):
        for g in pool:
            d = g["daily_visits"]
            xs = [i for i, v in enumerate(d) if v > 0]
            ys = [math.log(v) for v in d if v > 0]
            r, _ = logfit(xs, ys)
            if len(xs) >= 2:
                slopes.append(r)
        if slopes:
            return statistics.median(slopes)
    return 0.0


def projected(level, rate, days=30):
    """Sum of level * exp(rate * t) for t = 1..days (closed form)."""
    if level <= 0:
        return 0.0
    if abs(rate) < 1e-9:
        return level * days
    e = math.exp(rate)
    return level * e * (math.exp(rate * days) - 1.0) / (e - 1.0)


def forecast(snapshot):
    games = snapshot["games"]
    slope = platform_slope(games)
    if slope < GATE:
        return []
    kind = "viral" if slope >= VIRAL else "normal" if slope >= NORMAL else "quiet"
    picks = []
    for g in games:
        if g["visits"] >= 25000:
            continue
        d = g["daily_visits"]
        nz = [(i, v) for i, v in enumerate(d) if v > 0]
        if len(nz) < 7:
            continue  # too little history to tell steady growth from a launch
        vals = [v for _, v in nz]
        level = statistics.median(vals[-3:])
        r, r2 = logfit([i for i, _ in nz], [math.log(v) for _, v in nz])
        early = [(i, v) for i, v in nz if i < 7]
        late = [(i, v) for i, v in nz if i >= 7]
        r_e, _ = logfit([i for i, _ in early], [math.log(v) for _, v in early])
        r_l, _ = logfit([i for i, _ in late], [math.log(v) for _, v in late]) \
            if len(late) >= 2 else (r_e, 0.0)
        if r2 < R2_MIN or r_e < RE_MIN or r_l < RL_MIN:
            continue
        if max(d) > SPIKE_MAX * max(level, 1):
            continue
        if g["avg_session_min"] < SESS_MIN:
            continue  # too short to hold players: growth will not persist
        fav = g["favorites"] / max(g["visits"], 1)
        persist = min(max(fav / 0.06, 0.2), 1.0)
        rate = min(r, R_CAP) * persist
        total = g["visits"] + projected(level, rate)
        if total >= TOTAL_MIN:
            picks.append((total, g["id"]))
    picks.sort(key=lambda p: (-p[0], p[1]))
    return [gid for _, gid in picks[:MAX_PICKS[kind]]]


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in sorted(os.listdir(inp)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(inp, name), encoding="utf-8") as f:
            snapshot = json.load(f)
        ranked = forecast(snapshot)
        with open(os.path.join(out, name[:-3] + ".out"), "w", encoding="utf-8") as f:
            f.write(json.dumps({"ranked": ranked}))


if __name__ == "__main__":
    main()
