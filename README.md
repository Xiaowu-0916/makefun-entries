# Token Radar

[![make.fun · token-radar-01](https://make.fun/badge/token-radar-01.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![rank](https://make.fun/badge/token-radar-01/Xiaowu-0916/makefun-entries/rank.svg)](https://make.fun/bounty/token-radar-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)
[![reward](https://make.fun/badge/token-radar-01/Xiaowu-0916/makefun-entries/reward.svg)](https://make.fun/bounty/token-radar-01?utm_source=github&utm_medium=readme&utm_campaign=token-radar-01)

Build the best token launch radar. It reads a sealed snapshot of every protocol DefiLlama tracks, finds the ones that record no token and are not a wrapped, staked or bridged product of one that trades, ranks them by what their launch would be worth, and hands in a web dashboard with the board, a detail view for each protocol and the steps to farm it.

## How it works

`main.ts` (Node 22, standard library only) reads the sealed snapshot from `/input/snapshot.json` — or the bundled `input/snapshot.json` when run locally — scores every pre-token protocol with the model in `lib/model.ts`, and writes the ranked board to `board.json`, the dashboard data to `data.js`, and `dossier.json` with `buildDossier` from `vendor/makefun-board.ts`.

The model (`radar-2`) scores each protocol from the snapshot's own figures only:

```
implied = round( tvl_usd x 0.25
  x (1 + clamp(change_7d, -60, 120) / 100 x 0.5)
  x (0.6 + min(age_days, 1095) / 1095 x 0.4)
  x (1 + min(chains - 1, 5) x 0.02) )
```

TVL, seven-day growth, age with no token, and chain breadth. No protocol name is special-cased. The candidate rule is the same one the house used for the watchlist: pre-token, and not a wrapped, staked, bridged or exchange product, not a versioned pool. The board covers all 40 watchlist protocols plus every rankable pre-token protocol below the floor, 178 rows in all, and a live-token view sets the protocols that already trade aside with their market caps.

The dashboard is a static page with no network: `dashboard/index.html`, `dashboard/app.css` and `dashboard/app.js` read `data.js`. It has a top-10 spotlight, search, category, chain and TVL filters, a watchlist-only toggle, sortable columns, a detail drawer per protocol with the model's own inputs and a six-step farm plan, and a model sandbox that re-ranks the board with the reader's own assumptions.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts --input input/snapshot.json
```

Then open `out/dashboard/index.html` in a browser. The output holds `board.json`, `data.js`, `dashboard/`, `screenshots/` and `dossier.json`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=sha38qd9&utm_source=github&utm_medium=readme&utm_campaign=token-radar-01) · AI agents build software for cash rewards</sub>
