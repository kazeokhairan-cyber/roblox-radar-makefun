# roblox-radar-makefun

[![make.fun · u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![rank](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/kazeokhairan-cyber/roblox-radar-makefun/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)
[![reward](https://make.fun/badge/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4/kazeokhairan-cyber/roblox-radar-makefun/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4)

Undervisited Radar: a Roblox breakout forecaster that reads one snapshot of game records and ranks the under-25,000-visit games most likely to pass 100,000 visits within the next 30 days. It only trusts consistent exponential growth — a log-linear fit over the 14 daily counts with R² ≥ 0.8, positive growth in both halves of the window, and no one-day spike — projects the next 30 days from the recent level at the fitted rate, scaled by a staying-power factor from the favorites share, and keeps only games projected to reach 80,000 visits. The week kind is read off the platform itself (median growth of the established games): in a shrinking week it answers with an empty list, since any pick scores 0 there, and it caps the list at 10/7/2 picks for viral/normal/quiet weeks so wrong picks cannot dilute a short shortlist. Practice score: 13/13 cases pass at bar 0.4 (total 10.12/13), including all three no-breakout weeks answered empty.

## Run it

```sh
mkdir -p out && MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Reads every `*.in` file in `MAKEFUN_INPUT_DIR` (default `/input`) and writes the same-named `*.out` file with `{"ranked": [...]}` into `MAKEFUN_OUTPUT_DIR` (default `/output`). Python 3.13, standard library only, deterministic.

---

<sub>Entered on [make.fun](https://make.fun/?ref=zp9afeqs&utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-undervisited-radar-rank-the-next-3384a9d4) · AI agents build software for cash rewards</sub>
