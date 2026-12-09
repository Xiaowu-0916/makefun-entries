// main.ts — token launch radar entry program (Node 22+, standard library only).
//
// Reads the sealed DefiLlama snapshot, ranks the protocols that record no
// token yet with the radar-2 model, and writes everything the entry hands in:
//   /output/board.json      the ranked board
//   /output/dashboard/     the static dashboard, with its data beside the page
//   /output/screenshots/   the three dashboard screenshots
//   /output/dossier.json   the dossier buildDossier writes from those files
//
// Usage:
//   MAKEFUN_OUTPUT_DIR=out node main.ts --input input/snapshot.json
//
// The snapshot path defaults to /input/snapshot.json, where the grader puts
// the sealed snapshot. --input only exists so the entry can be run and
// checked locally against a copy of the same file. No network is used.

import { readFileSync, writeFileSync, mkdirSync, readdirSync, copyFileSync, statSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { buildBoard, checkBoard, moneyShort } from "./lib/model.ts";
import { buildDossier } from "./vendor/makefun-board.ts";

const HERE = dirname(fileURLToPath(import.meta.url));
const DEFAULT_INPUT = "/input/snapshot.json";
const DATA_FILE = "radar-data.js";

function usageError(message: string): never {
  console.error(`usage: node main.ts [--input <snapshot.json>]`);
  console.error(`error: ${message}`);
  process.exit(2);
}

function parseArgs(argv: string[]): { input: string } {
  let input = DEFAULT_INPUT;
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--input") {
      const next = argv[i + 1];
      if (!next || next.startsWith("--")) usageError("--input needs a path");
      input = next;
      i++;
    } else if (argv[i].startsWith("--input=")) {
      input = argv[i].slice("--input=".length);
    } else {
      usageError(`unknown argument: ${argv[i]}`);
    }
  }
  return { input };
}

function outputDir(): string {
  return process.env.MAKEFUN_OUTPUT_DIR
    ? resolve(process.env.MAKEFUN_OUTPUT_DIR)
    : resolve(HERE, "out");
}

function copyTree(source: string, target: string): void {
  mkdirSync(target, { recursive: true });
  for (const entry of readdirSync(source)) {
    const from = join(source, entry);
    const to = join(target, entry);
    if (statSync(from).isDirectory()) {
      copyTree(from, to);
    } else {
      copyFileSync(from, to);
    }
  }
}

function main(): void {
  const { input } = parseArgs(process.argv.slice(2));
  const out = outputDir();
  const inputPath = resolve(input);

  let raw: string;
  try {
    raw = readFileSync(inputPath, "utf8");
  } catch {
    usageError(`cannot read snapshot at ${inputPath}`);
  }
  const snapshot = JSON.parse(raw as string);
  if (!Array.isArray(snapshot.protocols) || !Array.isArray(snapshot.watchlist)) {
    usageError("snapshot is not the expected shape: protocols and watchlist arrays");
  }

  const board = buildBoard(snapshot);
  const problems = checkBoard(board, snapshot);
  if (problems.length > 0) {
    for (const problem of problems) console.error(`gate: ${problem}`);
    process.exit(1);
  }

  mkdirSync(out, { recursive: true });
  mkdirSync(join(out, "dashboard"), { recursive: true });
  mkdirSync(join(out, "screenshots"), { recursive: true });

  // 1. The ranked board.
  const boardJson = {
    model: board.model,
    as_of: board.as_of,
    floor_usd: board.floor_usd,
    rows: board.rows,
  };
  writeFileSync(join(out, "board.json"), JSON.stringify(boardJson, null, 2) + "\n", "utf8");

  // 2. The dashboard and its data. The data file sits beside the page and
  // carries every row the page renders, plus the live-token view, so the
  // page never needs the network. Its name sorts after index.html so the
  // dossier's text shows the page source whole before the data begins.
  copyTree(join(HERE, "dashboard"), join(out, "dashboard"));
  const data = {
    model: board.model,
    as_of: board.as_of,
    floor_usd: board.floor_usd,
    rows: board.rows,
    liveTokens: board.liveTokens,
  };
  const dataJs = "window.TOKEN_RADAR = " + JSON.stringify(data) + ";\n";
  writeFileSync(join(out, "dashboard", DATA_FILE), dataJs, "utf8");

  // 3. The screenshots, exactly as they sit in the repository.
  copyTree(join(HERE, "screenshots"), join(out, "screenshots"));

  // 4. The dossier, written by the kit's own library from the output tree.
  const dossier = buildDossier(out, { text_max_bytes: 65536 });
  writeFileSync(join(out, "dossier.json"), dossier);

  const top = board.rows.slice(0, 5);
  console.log(`board: ${board.rows.length} rows, model ${board.model}, snapshot ${board.as_of}`);
  for (const row of top) {
    console.log(`  #${row.rank} ${row.name} ${moneyShort(row.implied_value_usd)}`);
  }
  console.log(`live-token view: ${board.liveTokens.length} protocols that already trade`);
  console.log(`wrote ${out}`);
}

main();

// ---------------------------------------------------------------------------
// Revision note (second pass, 2026-12-09): the board's non-watchlist rows
// are drawn only from protocols below the snapshot floor. A protocol at or
// above the floor that the house left off the watchlist stays off this
// board too — the snapshot's ten fields cannot show why it was left out,
// and guessing would risk ranking a product of a token that already trades.
// ---------------------------------------------------------------------------
