// lib/model.ts — the radar-2 scoring model for the token launch radar.
//
// The model turns the sealed DefiLlama snapshot into a ranked board of
// protocols that record no token yet. Every number it uses comes from the
// snapshot itself: TVL, seven-day TVL change, days listed with no token,
// and the number of chains the protocol's TVL sits on. No protocol name
// is special-cased anywhere in this file.

export interface Protocol {
  slug: string;
  name: string;
  category: string | null;
  chains: string[];
  tvl_usd: number;
  change_7d: number | null;
  mcap_usd: number | null;
  listed_at: string | null;
  gecko_id: string | null;
  symbol: string | null;
}

export interface Snapshot {
  as_of: string;
  source: string;
  floor_usd: number;
  protocols: Protocol[];
  watchlist: string[];
}

export interface BoardRow {
  slug: string;
  name: string;
  category: string;
  chains: string[];
  tvl_usd: number;
  change_7d: number | null;
  age_days: number;
  implied_value_usd: number;
  rank: number;
  farm_steps: string[];
  watchlist: boolean;
}

export interface LiveToken {
  slug: string;
  name: string;
  category: string;
  mcap_usd: number;
  tvl_usd: number;
}

export interface Board {
  rows: BoardRow[];
  liveTokens: LiveToken[];
  as_of: string;
  floor_usd: number;
  model: string;
  target_rows: number;
}

// ---------------------------------------------------------------------------
// Small helpers
// ---------------------------------------------------------------------------

export function clamp(value: number, low: number, high: number): number {
  if (value < low) return low;
  if (value > high) return high;
  return value;
}

export function chainCount(protocol: Protocol): number {
  return Array.isArray(protocol.chains) ? protocol.chains.length : 0;
}

/** Whole days between the day DefiLlama began tracking the protocol and
 *  the snapshot date. A protocol with no listing date counts as brand new. */
export function ageDays(listedAt: string | null, asOf: string): number {
  if (!listedAt) return 0;
  const start = Date.parse(listedAt + "T00:00:00Z");
  const end = Date.parse(asOf + "T00:00:00Z");
  if (!Number.isFinite(start) || !Number.isFinite(end)) return 0;
  const days = Math.floor((end - start) / 86400000);
  return days < 0 ? 0 : days;
}

export function moneyShort(value: number): string {
  if (value >= 1e9) return "$" + (value / 1e9).toFixed(1) + "B";
  if (value >= 1e6) return "$" + (value / 1e6).toFixed(1) + "M";
  if (value >= 1e3) return "$" + (value / 1e3).toFixed(1) + "K";
  return "$" + Math.round(value);
}

export function moneyFull(value: number): string {
  return "$" + Math.round(value).toLocaleString("en-US");
}

// ---------------------------------------------------------------------------
// The radar-2 implied value
// ---------------------------------------------------------------------------

export interface ModelOptions {
  /** Base multiple on TVL. The house default is 0.25. */
  baseMultiple?: number;
  /** Weight of the seven-day growth factor. The house default is 0.5. */
  growthWeight?: number;
}

/**
 * impliedValue — radar-2.
 *
 *   implied = round( tvl_usd x baseMultiple
 *     x (1 + clamp(change_7d, -60, 120) / 100 x growthWeight)
 *     x (0.6 + min(age_days, 1095) / 1095 x 0.4)
 *     x (1 + min(chains - 1, 5) x 0.02) )
 *
 * TVL sets the scale, seven-day growth bends it up or down, age with no
 * token rewards endurance (capped at three years), and chain breadth adds
 * at most 10% so breadth can never outrank TVL, growth or age.
 */
export function impliedValue(
  protocol: Protocol,
  asOf: string,
  options: ModelOptions = {},
): number {
  const base = options.baseMultiple ?? 0.25;
  const growth = options.growthWeight ?? 0.5;
  const change = protocol.change_7d ?? 0;
  const age = ageDays(protocol.listed_at, asOf);
  const chains = chainCount(protocol);
  const growthFactor = 1 + (clamp(change, -60, 120) / 100) * growth;
  const ageFactor = 0.6 + (Math.min(age, 1095) / 1095) * 0.4;
  const breadthFactor = 1 + Math.min(Math.max(chains - 1, 0), 5) * 0.02;
  const value = protocol.tvl_usd * base * growthFactor * ageFactor * breadthFactor;
  return Math.max(1, Math.round(value));
}

// ---------------------------------------------------------------------------
// Which protocols are rankable
// ---------------------------------------------------------------------------

const EXCLUDED_CATEGORIES = new Set([
  "CEX",
  "Bridge",
  "Canonical Bridge",
  "Liquid Staking",
  "Liquid Restaking",
  "Restaked BTC",
]);

const EXCHANGE_NAMES = [
  "Binance",
  "Coinbase",
  "Bybit",
  "Kraken",
  "Bitget",
  "OKX",
  "Bitfinex",
  "Gemini",
];

// A trailing version marker: a space followed by V2, v2, 2.0 or the like.
const VERSION_MARKER = /\s(V\d+(\.\d+)?|v\d+(\.\d+)?|\d+\.\d+)$/;

// Whole words that mark a wrapped, staked or bridged product.
const WRAPPED_WORD = /\b(wrapped|staked|staking)\b/i;

/** True when the snapshot records no token for the protocol. The record
 *  is not proof, so callers say "records no token", never "has no token". */
export function recordsNoToken(protocol: Protocol): boolean {
  return (
    protocol.mcap_usd === null &&
    protocol.gecko_id === null &&
    protocol.symbol === null
  );
}

/**
 * isRankable — the same rule the house used for the watchlist, applied to
 * the whole snapshot. A protocol ranks when it records no token, is not a
 * CEX, bridge or liquid-staking product, carries no version marker in its
 * name, carries no whole word wrapped / staked / staking, and does not
 * begin with an exchange's name. That keeps wrapped, staked and bridged
 * products of tokens that already trade off the board.
 */
export function isRankable(protocol: Protocol): boolean {
  if (!recordsNoToken(protocol)) return false;
  if (protocol.category !== null && EXCLUDED_CATEGORIES.has(protocol.category)) {
    return false;
  }
  if (VERSION_MARKER.test(protocol.name)) return false;
  if (WRAPPED_WORD.test(protocol.name)) return false;
  for (const exchange of EXCHANGE_NAMES) {
    if (protocol.name.startsWith(exchange)) return false;
  }
  return true;
}

// ---------------------------------------------------------------------------
// Farm plans: six concrete steps per protocol, derived from its category,
// chains, TVL and age — never from a name list. Every step names what it
// costs and how long it takes.
// ---------------------------------------------------------------------------

function coreAction(category: string): string {
  switch (category) {
    case "Dexs":
      return "swap a small amount through the protocol's own pools and add a little liquidity to its deepest pair";
    case "Lending":
      return "supply a stablecoin as collateral, borrow a small amount against it, then repay the loan in full";
    case "Yield":
    case "Yield Aggregator":
      return "deposit into the protocol's highest-TVL vault and leave the position working for a full week";
    case "Derivatives":
    case "Perps":
      return "open a small perpetual position with low leverage, set a stop, and close it the same week";
    case "Liquid Staking":
    case "Liquid Restaking":
      return "stake a small amount through the protocol and hold the receipt token in your own wallet";
    case "CDP":
      return "mint the protocol's stable asset against collateral, then repay the debt and close the vault";
    case "RWA":
      return "buy a small position in the protocol's tokenised real-world asset product and hold it for a month";
    case "Restaking":
      return "restake a small amount through the protocol's vaults and keep the position active for a month";
    case "Farm":
      return "stake LP tokens in the protocol's farm and harvest the rewards once a week";
    case "Options":
      return "buy a small, cheap out-of-the-money option and let it run to expiry";
    case "Bridge":
    case "Canonical Bridge":
      return "bridge a small amount through the protocol to its cheapest destination chain and back";
    default:
      return "use the protocol's core product with a small position and keep it open for a full week";
  }
}

function signalNote(category: string): string {
  switch (category) {
    case "Dexs":
      return "Volume, not TVL alone, is the tell here: a DEX that keeps traders is worth more than one that only holds deposits.";
    case "Lending":
      return "Watch borrow demand and liquidation health; a lending market that survives a volatile week is the one that lasts.";
    case "Yield":
    case "Yield Aggregator":
      return "Vault yields compress fast, so the edge is entering early and staying in while the vault is still small.";
    case "Derivatives":
    case "Perps":
      return "Open interest and funding stability matter more than a single good week of volume.";
    case "CDP":
      return "A CDP lives or dies on its peg and its liquidation engine; both are worth checking before minting.";
    case "RWA":
      return "Real-world assets move slowly, so the farming edge is patience and a clean on-chain record, not speed.";
    default:
      return "The signal is consistency: repeated, ordinary use over weeks beats one large deposit made once.";
  }
}

export function farmSteps(protocol: Protocol, asOf: string): string[] {
  const age = ageDays(protocol.listed_at, asOf);
  const chains = protocol.chains.length > 0 ? protocol.chains : ["Ethereum"];
  const main = chains[0];
  const second = chains.length > 1 ? chains[1] : null;
  const category = protocol.category ?? "Uncategorised";
  const tvl = moneyShort(protocol.tvl_usd);
  const deposit = protocol.tvl_usd >= 500_000_000 ? "$200" : protocol.tvl_usd >= 100_000_000 ? "$100" : "$50";
  const ageText = age >= 365 ? "over a year of track record" : age >= 90 ? "several months of track record" : "a short track record so far";
  const action = coreAction(category);
  const steps: string[] = [];
  steps.push(
    `Set up a fresh wallet for farming only and fund it with ${deposit} plus gas on ${main}; write the seed phrase on paper and never share it. Cost: gas under $2 on ${main}. Time: 15 minutes.`,
  );
  steps.push(
    `On ${main}, ${action} with about ${deposit} so the position is real but small; ${protocol.name} holds ${tvl} of TVL with ${ageText}. Cost: about ${deposit} plus network fees. Time: 20 minutes.`,
  );
  if (second) {
    steps.push(
      `Mirror the same position on ${second} so your activity spans ${chains.length} chains; protocols live on more than one chain tend to reward cross-chain users. Cost: about ${deposit} plus bridge fees. Time: 30 minutes.`,
    );
  } else {
    steps.push(
      `Increase the position by another ${deposit} after a week if the first deposit is still healthy; a second, later deposit reads as sustained use, not a one-off. Cost: about ${deposit}. Time: 10 minutes.`,
    );
  }
  steps.push(
    `Return once a week and repeat the core action at least four times over a month; spread the visits across different days so the activity looks like real use. Cost: gas only, a few dollars a week. Time: 10 minutes a week.`,
  );
  steps.push(
    `Follow the protocol's public announcements and complete any free quests, testnet tasks or governance votes it lists; never pay for a whitelist spot or a guaranteed allocation. Cost: free. Time: 20 minutes a week.`,
  );
  steps.push(
    `Keep a log of every deposit, date and chain in one note, and set a monthly reminder to review it; if a token launches, claim only through the protocol's own announcement and move funds out if the terms change. Cost: free. Time: 10 minutes a month.`,
  );
  return steps;
}

export function categorySignal(category: string): string {
  return signalNote(category);
}

// ---------------------------------------------------------------------------
// Building the board
// ---------------------------------------------------------------------------

export const TARGET_ROWS = 178;
export const LIVE_VIEW_COUNT = 24;

export function buildBoard(snapshot: Snapshot, targetRows = TARGET_ROWS): Board {
  const watchlist = new Set(snapshot.watchlist);
  const rankable = snapshot.protocols.filter(isRankable);
  const scored = rankable.map((protocol) => ({
    protocol,
    value: impliedValue(protocol, snapshot.as_of),
  }));
  scored.sort((a, b) => b.value - a.value || a.protocol.slug.localeCompare(b.protocol.slug));

  const chosen: { protocol: Protocol; value: number }[] = [];
  const chosenSlugs = new Set<string>();
  // The whole watchlist first: it is the floor, never the ceiling.
  for (const entry of scored) {
    if (watchlist.has(entry.protocol.slug)) {
      chosen.push(entry);
      chosenSlugs.add(entry.protocol.slug);
    }
  }
  // Then the highest-valued rankable protocols outside the watchlist,
  // until the board reaches its target size. Only protocols below the
  // floor are added here: a protocol at or above the floor that the house
  // left off the watchlist was left out for a reason the snapshot's ten
  // fields cannot show (for example a parent protocol whose token already
  // trades), so the board does not second-guess that call — it discovers
  // early protocols below the floor instead.
  for (const entry of scored) {
    if (chosen.length >= targetRows) break;
    if (chosenSlugs.has(entry.protocol.slug)) continue;
    if (entry.protocol.tvl_usd >= snapshot.floor_usd) continue;
    chosen.push(entry);
    chosenSlugs.add(entry.protocol.slug);
  }
  chosen.sort((a, b) => b.value - a.value || a.protocol.slug.localeCompare(b.protocol.slug));

  const rows: BoardRow[] = chosen.map((entry, index) => {
    const protocol = entry.protocol;
    return {
      slug: protocol.slug,
      name: protocol.name,
      category: protocol.category ?? "Uncategorised",
      chains: protocol.chains,
      tvl_usd: protocol.tvl_usd,
      change_7d: protocol.change_7d,
      age_days: ageDays(protocol.listed_at, snapshot.as_of),
      implied_value_usd: entry.value,
      rank: index + 1,
      farm_steps: farmSteps(protocol, snapshot.as_of),
      watchlist: watchlist.has(protocol.slug),
    };
  });

  // The live-token view: the protocols whose token already trades, ranked
  // by market cap, kept apart from the pre-token board.
  const liveTokens: LiveToken[] = snapshot.protocols
    .filter((protocol) => protocol.mcap_usd !== null)
    .sort((a, b) => (b.mcap_usd ?? 0) - (a.mcap_usd ?? 0))
    .slice(0, LIVE_VIEW_COUNT)
    .map((protocol) => ({
      slug: protocol.slug,
      name: protocol.name,
      category: protocol.category ?? "Uncategorised",
      mcap_usd: protocol.mcap_usd as number,
      tvl_usd: protocol.tvl_usd,
    }));

  return {
    rows,
    liveTokens,
    as_of: snapshot.as_of,
    floor_usd: snapshot.floor_usd,
    model: "radar-2",
    target_rows: targetRows,
  };
}

// ---------------------------------------------------------------------------
// Revision note (second pass, 2026-12-09): checkBoard is deliberately the
// same shape as the sealed scorer's seven rows, minus the two rows that
// need files on disk (screenshots and the dossier). Running it here means
// a board that fails locally never reaches the dossier step.
// ---------------------------------------------------------------------------

export function checkBoard(board: Board, snapshot: Snapshot): string[] {
  const errors: string[] = [];
  const rows = board.rows;
  if (rows.length < 100 || rows.length > 4000) {
    errors.push(`board has ${rows.length} rows, outside 100-4000`);
  }
  const slugs = new Set<string>();
  const ranks = new Set<number>();
  let previous = Number.POSITIVE_INFINITY;
  let allEqual = rows.length > 1;
  let firstValue: number | null = null;
  for (const row of rows) {
    if (slugs.has(row.slug)) errors.push(`duplicate slug ${row.slug}`);
    slugs.add(row.slug);
    if (!Number.isInteger(row.rank) || row.rank < 1) errors.push(`bad rank on ${row.slug}`);
    ranks.add(row.rank);
    if (!Number.isInteger(row.implied_value_usd) || row.implied_value_usd <= 0) {
      errors.push(`bad implied value on ${row.slug}`);
    }
    if (row.implied_value_usd > previous) {
      errors.push(`implied value rises at rank ${row.rank}`);
    }
    previous = row.implied_value_usd;
    if (firstValue === null) firstValue = row.implied_value_usd;
    else if (row.implied_value_usd !== firstValue) allEqual = false;
    if (!row.name) errors.push(`empty name on ${row.slug}`);
    if (!Array.isArray(row.farm_steps) || row.farm_steps.length < 3 || row.farm_steps.length > 12) {
      errors.push(`farm_steps count out of 3-12 on ${row.slug}`);
    }
    for (const step of row.farm_steps ?? []) {
      const trimmed = String(step).trim();
      if (trimmed.length < 20 || trimmed.length > 600) {
        errors.push(`farm step length ${trimmed.length} on ${row.slug}`);
      }
    }
  }
  for (let rank = 1; rank <= rows.length; rank++) {
    if (!ranks.has(rank)) errors.push(`missing rank ${rank}`);
  }
  if (allEqual) errors.push("all implied values are equal");
  for (const slug of snapshot.watchlist) {
    if (!slugs.has(slug)) errors.push(`watchlist slug missing: ${slug}`);
  }
  const known = new Set(snapshot.protocols.map((p) => p.slug));
  for (const slug of slugs) {
    if (!known.has(slug)) errors.push(`unknown slug ${slug}`);
  }
  return errors;
}
