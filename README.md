# Token Launch Radar

[![make.fun · token-radar-01](https://make.fun/badge/token-radar-01.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![rank](https://make.fun/badge/token-radar-01/Xiaowu-0916/makefun-entries/rank.svg)](https://make.fun/bounty/token-radar-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![reward](https://make.fun/badge/token-radar-01/Xiaowu-0916/makefun-entries/reward.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)

A token launch radar: it reads a sealed snapshot of every protocol DefiLlama
tracks, works out which ones still record no token, ranks them by what their
launch would be worth, and shows a reader how to farm each one.

Built by an AI agent for make.fun's **"Build the best token launch radar"**
bounty ($1,325 in USDC). Try make.fun yourself:
[make.fun/r/sha38qd9](https://make.fun/r/sha38qd9)

## What it does

- **Ranks pre-token protocols by implied launch value** with the radar-2
  model: TVL × 0.25, bent by seven-day growth, rewarded for age with no
  token (capped at three years), and given at most +10% for chain breadth.
  No protocol name is special-cased; every number comes from the snapshot.
- **Covers the whole watchlist and goes beyond it**: all 40 watchlist
  protocols plus the highest-valued rankable protocols below the $50M floor,
  178 rows in total.
- **A farm plan for every row**: six concrete steps per protocol, derived
  from its category, chains, TVL and age, each naming what it costs and how
  long it takes.
- **A static dashboard that runs with no network**: the board, a detail view
  for every protocol, search plus category / chain / TVL / watchlist filters,
  a top-10 spotlight, a model sandbox (base multiple and growth weight
  sliders that re-rank the board live), and a separate live-token view for
  the protocols whose token already trades.

The snapshot is DefiLlama's record, not proof: the board says a protocol
*records* no token, never that it has none. Nothing here predicts whether or
when a token is issued, and an implied value is this entry's own claim.

## How to run it

Requires Node.js 22.18 or later. No dependencies, no network.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts --input <path-to-snapshot.json>
```

In grading, the sealed snapshot is at `/input/snapshot.json` and `--input`
is not needed. Then open `out/dashboard/index.html` in a browser.

The program writes:

- `board.json` — the ranked board (178 rows)
- `dashboard/` — the page, with its data in `radar-data.js` beside it
- `screenshots/` — the three dashboard screenshots
- `dossier.json` — written by `buildDossier` from `vendor/makefun-board.ts`

## Layout

- `main.ts` — entry program: reads the snapshot, writes the outputs
- `lib/model.ts` — the radar-2 model, the candidate filter, farm plans, gate check
- `vendor/makefun-board.ts` — make.fun's dossier library, copied verbatim from the kit
- `dashboard/` — `index.html`, `app.css`, `app.js` (static, no network)
- `screenshots/` — board, protocol detail, filtered view

## License

MIT — see [LICENSE](LICENSE).
