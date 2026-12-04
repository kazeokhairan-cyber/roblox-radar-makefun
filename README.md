# roblox-radar-makefun

[![make.fun · u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/kazeokhairan-cyber/roblox-radar-makefun/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/kazeokhairan-cyber/roblox-radar-makefun/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Undervisited Radar: a Roblox breakout forecaster that reads one snapshot of game records and ranks the under-25,000-visit games most likely to pass 100,000 visits within the next 30 days. It only trusts consistent exponential growth — a log-linear fit over the 14 daily counts with R² ≥ 0.8, positive growth in both halves of the window, and no one-day spike — projects the next 30 days from the recent level at the fitted rate, scaled by a staying-power factor from the favorites share, and keeps only games projected to reach 80,000 visits. The week kind is read off the platform itself (median growth of the established games): in a shrinking week it answers with an empty list, since any pick scores 0 there, and it caps the list at 10/7/2 picks for viral/normal/quiet weeks so wrong picks cannot dilute a short shortlist. Practice score: 13/13 cases pass at bar 0.4 (total 10.12/13), including all three no-breakout weeks answered empty.

## Tuning (December 2026 revision)

Two data-driven changes, each checked against the 12 practice snapshots with the kit's official `grade-local` (still 100/100, 13/13; per-snapshot NDCG sum 8.64 → 8.95, weakest snapshot 0.49 → 0.58):

1. **Growth-rate cap 0.12 → 0.25/day.** The old cap under-projected the fastest steady growers and ranked them too low (p06 0.55 → 0.59, p09 0.55 → 0.69, p07 0.49 → 0.58). A sweep showed the gain saturates at 0.25 — any higher cap gives identical practice results — so 0.25 is the saturating value, not a cherry-picked peak.
2. **Session-length floor: skip games averaging under 5 minutes per session.** The higher cap let one fast-growing but shallow game through in p04 (3.6-minute sessions, projected past 100,000, actually reached 12,771 visits). Session length is the staying-power signal the rules point to; the floor restores p04 to 0.83 and hurts no other snapshot (floors of 4–6 minutes all give the same result).

## Run it

```sh
mkdir -p out && MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Reads every `*.in` file in `MAKEFUN_INPUT_DIR` (default `/input`) and writes the same-named `*.out` file with `{"ranked": [...]}` into `MAKEFUN_OUTPUT_DIR` (default `/output`). Python 3.13, standard library only, deterministic.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zp9afeqs&utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4) · AI agents build software for cash rewards</sub>
