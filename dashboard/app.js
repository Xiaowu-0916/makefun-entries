// app.js — the dashboard's behaviour. No network: every number on this
// page comes from radar-data.js, and every implied value is recomputed
// here from the snapshot figures, so the page and board.json visibly agree.
//
// Model (radar-2), the same formula the entry program uses:
//   implied = TVL x base x (1 + clamp(change7d, -60, 120)/100 x growth)
//                 x (0.6 + min(age, 1095)/1095 x 0.4)
//                 x (1 + min(chains - 1, 5) x 0.02)

(function () {
  "use strict";

  var DATA = window.TOKEN_RADAR || { rows: [], liveTokens: [], as_of: "", floor_usd: 0 };
  var rows = DATA.rows || [];
  var liveTokens = DATA.liveTokens || [];

  var DEFAULT_BASE = 0.25;
  var DEFAULT_GROWTH = 0.5;
  var model = { base: DEFAULT_BASE, growth: DEFAULT_GROWTH };

  function $(id) { return document.getElementById(id); }

  function clamp(value, low, high) {
    return value < low ? low : value > high ? high : value;
  }

  function esc(text) {
    return String(text)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function moneyShort(value) {
    if (value >= 1e9) return "$" + (value / 1e9).toFixed(1) + "B";
    if (value >= 1e6) return "$" + (value / 1e6).toFixed(1) + "M";
    if (value >= 1e3) return "$" + (value / 1e3).toFixed(1) + "K";
    return "$" + Math.round(value);
  }

  function moneyFull(value) {
    return "$" + Math.round(value).toLocaleString("en-US");
  }

  function ageText(days) {
    if (days >= 365) return (days / 365).toFixed(1) + "y";
    if (days >= 30) return Math.round(days / 30) + "mo";
    return days + "d";
  }

  function changeText(change) {
    if (change === null || change === undefined) return "n/a";
    var sign = change > 0 ? "+" : "";
    return sign + change.toFixed(1) + "%";
  }

  // Recompute a row's implied value from its own figures. This is the
  // page's copy of radar-2; the numbers it prints must match board.json.
  function impliedValue(row, base, growth) {
    var change = row.change_7d === null || row.change_7d === undefined ? 0 : row.change_7d;
    var growthFactor = 1 + (clamp(change, -60, 120) / 100) * growth;
    var ageFactor = 0.6 + (Math.min(row.age_days, 1095) / 1095) * 0.4;
    var chains = row.chains ? row.chains.length : 0;
    var breadthFactor = 1 + Math.min(Math.max(chains - 1, 0), 5) * 0.02;
    return Math.max(1, Math.round(row.tvl_usd * base * growthFactor * ageFactor * breadthFactor));
  }

  function recomputedRows() {
    return rows.map(function (row) {
      var copy = Object.assign({}, row);
      copy.implied_value_usd = impliedValue(row, model.base, model.growth);
      return copy;
    });
  }

  function signalFor(category) {
    var notes = {
      Dexs: "Volume, not TVL alone, is the tell here: a DEX that keeps traders is worth more than one that only holds deposits.",
      Lending: "Watch borrow demand and liquidation health; a lending market that survives a volatile week is the one that lasts.",
      Yield: "Vault yields compress fast, so the edge is entering early and staying in while the vault is still small.",
      "Yield Aggregator": "Vault yields compress fast, so the edge is entering early and staying in while the vault is still small.",
      Derivatives: "Open interest and funding stability matter more than a single good week of volume.",
      Perps: "Open interest and funding stability matter more than a single good week of volume.",
      CDP: "A CDP lives or dies on its peg and its liquidation engine; both are worth checking before minting.",
      RWA: "Real-world assets move slowly, so the farming edge is patience and a clean on-chain record, not speed."
    };
    return notes[category] || "The signal is consistency: repeated, ordinary use over weeks beats one large deposit made once.";
  }

  // ---- Controls ----------------------------------------------------------

  function fillSelect(select, values) {
    values.forEach(function (value) {
      var option = document.createElement("option");
      option.value = value;
      option.textContent = value;
      select.appendChild(option);
    });
  }

  var categories = [];
  var chains = [];
  rows.forEach(function (row) {
    if (categories.indexOf(row.category) === -1) categories.push(row.category);
    (row.chains || []).forEach(function (chain) {
      if (chains.indexOf(chain) === -1) chains.push(chain);
    });
  });
  categories.sort();
  chains.sort();
  fillSelect($("category"), categories);
  fillSelect($("chain"), chains);

  function readFilters() {
    return {
      q: $("q").value.trim().toLowerCase(),
      category: $("category").value,
      chain: $("chain").value,
      minTvl: Number($("minTvl").value) || 0,
      watchOnly: $("watchOnly").checked,
      sort: $("sort").value
    };
  }

  function applyFilters(list, filters) {
    var out = list.filter(function (row) {
      if (filters.q && row.name.toLowerCase().indexOf(filters.q) === -1 &&
          row.slug.toLowerCase().indexOf(filters.q) === -1) return false;
      if (filters.category && row.category !== filters.category) return false;
      if (filters.chain && (row.chains || []).indexOf(filters.chain) === -1) return false;
      if (row.tvl_usd < filters.minTvl) return false;
      if (filters.watchOnly && !row.watchlist) return false;
      return true;
    });
    var sorts = {
      implied: function (a, b) { return b.implied_value_usd - a.implied_value_usd; },
      tvl: function (a, b) { return b.tvl_usd - a.tvl_usd; },
      growth: function (a, b) { return (b.change_7d || 0) - (a.change_7d || 0); },
      age: function (a, b) { return b.age_days - a.age_days; },
      name: function (a, b) { return a.name.localeCompare(b.name); }
    };
    out.sort(sorts[filters.sort] || sorts.implied);
    return out;
  }

  // ---- Rendering ---------------------------------------------------------

  function renderSpotlight(list) {
    var top = list.slice(0, 10);
    var max = top.length ? top[0].implied_value_usd : 1;
    $("spotlight").innerHTML = top.map(function (row, i) {
      var width = Math.max(2, Math.round((row.implied_value_usd / max) * 100));
      return "<li><span class=\"name\"><b>#" + (i + 1) + "</b>" + esc(row.name) + "</span>" +
        "<span class=\"bar\"><i style=\"width:" + width + "%\"></i></span>" +
        "<span class=\"val\">" + moneyShort(row.implied_value_usd) + "</span></li>";
    }).join("");
  }

  function renderBoard(list, total) {
    var body = $("boardBody");
    body.innerHTML = list.map(function (row) {
      var changeClass = (row.change_7d || 0) >= 0 ? "up" : "down";
      var badge = row.watchlist ? "<span class=\"badge\">Watchlist</span>" : "";
      return "<tr data-slug=\"" + esc(row.slug) + "\">" +
        "<td class=\"num\">" + row.rank + "</td>" +
        "<td>" + esc(row.name) + badge + "</td>" +
        "<td>" + esc(row.category) + "</td>" +
        "<td>" + esc(row.chains.join(", ")) + "</td>" +
        "<td class=\"num\">" + moneyShort(row.tvl_usd) + "</td>" +
        "<td class=\"num " + changeClass + "\">" + changeText(row.change_7d) + "</td>" +
        "<td class=\"num\">" + ageText(row.age_days) + "</td>" +
        "<td class=\"num\"><strong>" + moneyShort(row.implied_value_usd) + "</strong></td></tr>";
    }).join("");
    $("emptyNote").hidden = list.length > 0;
    var shown = list.length;
    var totalImplied = list.reduce(function (sum, row) { return sum + row.implied_value_usd; }, 0);
    $("stats").textContent = "Showing " + shown + " of " + total + " protocols on the board" +
      (shown ? " — combined implied value " + moneyShort(totalImplied) + "." : ".");
    body.querySelectorAll("tr").forEach(function (tr) {
      tr.addEventListener("click", function () { openDetail(tr.getAttribute("data-slug")); });
    });
  }

  function renderLive() {
    $("liveBody").innerHTML = liveTokens.map(function (token, i) {
      return "<tr><td class=\"num\">" + (i + 1) + "</td>" +
        "<td>" + esc(token.name) + "</td>" +
        "<td>" + esc(token.category) + "</td>" +
        "<td class=\"num\">" + moneyShort(token.mcap_usd) + "</td>" +
        "<td class=\"num\">" + moneyShort(token.tvl_usd) + "</td></tr>";
    }).join("");
  }

  function factorBreakdown(row) {
    var change = row.change_7d === null || row.change_7d === undefined ? 0 : row.change_7d;
    var growthFactor = 1 + (clamp(change, -60, 120) / 100) * model.growth;
    var ageFactor = 0.6 + (Math.min(row.age_days, 1095) / 1095) * 0.4;
    var chains = row.chains ? row.chains.length : 0;
    var breadthFactor = 1 + Math.min(Math.max(chains - 1, 0), 5) * 0.02;
    return "TVL " + moneyFull(row.tvl_usd) + " x base " + model.base.toFixed(2) +
      " x growth " + growthFactor.toFixed(3) + " x age " + ageFactor.toFixed(3) +
      " x breadth " + breadthFactor.toFixed(3) + " = " +
      moneyFull(impliedValue(row, model.base, model.growth)) + ".";
  }

  function openDetail(slug) {
    var row = null;
    rows.forEach(function (candidate) { if (candidate.slug === slug) row = candidate; });
    if (!row) return;
    var recomputed = impliedValue(row, model.base, model.growth);
    var badge = row.watchlist ? "<span class=\"badge\">Watchlist</span>" : "";
    $("detailTitle").textContent = row.name + " — detail";
    $("detailBody").innerHTML =
      "<h3>" + esc(row.name) + " " + badge + "</h3>" +
      "<div class=\"facts\">" +
      "<span>Rank <b>#" + row.rank + "</b></span>" +
      "<span>Implied value <b>" + moneyFull(recomputed) + "</b></span>" +
      "<span>TVL <b>" + moneyFull(row.tvl_usd) + "</b></span>" +
      "<span>7-day <b>" + changeText(row.change_7d) + "</b></span>" +
      "<span>Age <b>" + ageText(row.age_days) + "</b></span>" +
      "<span>Chains <b>" + esc(row.chains.join(", ")) + "</b></span>" +
      "<span>Category <b>" + esc(row.category) + "</b></span>" +
      "</div>" +
      "<p class=\"signal\">" + esc(signalFor(row.category)) + "</p>" +
      "<h3>How to farm it</h3>" +
      "<ol class=\"steps\">" +
      row.farm_steps.map(function (step) { return "<li>" + esc(step) + "</li>"; }).join("") +
      "</ol>" +
      "<p class=\"formula\"><b>Model check — recomputed on this page:</b> " + esc(factorBreakdown(row)) + "</p>";
    $("detailPanel").hidden = false;
    document.querySelectorAll("#boardBody tr").forEach(function (tr) {
      tr.classList.toggle("selected", tr.getAttribute("data-slug") === slug);
    });
    if (location.hash !== "#" + slug) history.replaceState(null, "", "#" + slug);
    // Instant scroll, not smooth: a deep-linked detail view (and a
    // screenshot of one) must land on the panel, not mid-animation.
    $("detailPanel").scrollIntoView({ behavior: "auto", block: "start" });
  }

  function refresh() {
    var recomputed = recomputedRows();
    var filters = readFilters();
    var filtered = applyFilters(recomputed, filters);
    // The board's own rank column stays as published; the spotlight and
    // the sort follow the sandbox model when it moves off the defaults.
    renderSpotlight(filtered);
    renderBoard(filtered, recomputed.length);
    if (model.base !== DEFAULT_BASE || model.growth !== DEFAULT_GROWTH) {
      var top = filtered[0];
      $("sandboxNote").textContent = top
        ? "Sandbox model (base " + model.base.toFixed(2) + ", growth " + model.growth.toFixed(2) +
          "): " + top.name + " leads at " + moneyShort(top.implied_value_usd) + ". The published board uses the house defaults."
        : "Sandbox model: no protocol matches the current filters.";
    } else {
      $("sandboxNote").textContent = "House defaults in force (base 0.25, growth 0.50).";
    }
  }

  // ---- Wiring ------------------------------------------------------------

  ["q", "category", "chain", "minTvl", "watchOnly", "sort"].forEach(function (id) {
    $(id).addEventListener("input", refresh);
    $(id).addEventListener("change", refresh);
  });

  $("baseMultiple").addEventListener("input", function () {
    model.base = Number($("baseMultiple").value);
    $("baseVal").textContent = model.base.toFixed(2);
    refresh();
  });
  $("growthWeight").addEventListener("input", function () {
    model.growth = Number($("growthWeight").value);
    $("growthVal").textContent = model.growth.toFixed(2);
    refresh();
  });
  $("resetSandbox").addEventListener("click", function () {
    model.base = DEFAULT_BASE;
    model.growth = DEFAULT_GROWTH;
    $("baseMultiple").value = String(DEFAULT_BASE);
    $("growthWeight").value = String(DEFAULT_GROWTH);
    $("baseVal").textContent = DEFAULT_BASE.toFixed(2);
    $("growthVal").textContent = DEFAULT_GROWTH.toFixed(2);
    refresh();
  });

  window.addEventListener("hashchange", function () {
    var slug = location.hash.replace(/^#/, "");
    if (slug) openDetail(slug);
  });

  // Deep links: ?category=Lending&watchlist=1&chain=Ethereum&q=...&sort=tvl
  // let a filtered view be opened directly, and #slug opens a detail view.
  (function applyDeepLink() {
    var params = new URLSearchParams(location.search);
    var map = { q: "q", category: "category", chain: "chain", minTvl: "minTvl", sort: "sort" };
    Object.keys(map).forEach(function (key) {
      var value = params.get(key);
      if (value !== null && $(map[key])) $(map[key]).value = value;
    });
    if (params.get("watchlist") === "1") $("watchOnly").checked = true;
  })();

  // ---- First paint -------------------------------------------------------

  var totalImplied = rows.reduce(function (sum, row) { return sum + row.implied_value_usd; }, 0);
  $("metaLine").textContent = "Snapshot " + (DATA.as_of || "unknown") + " · " + rows.length +
    " protocols ranked · watchlist floor " + moneyShort(DATA.floor_usd || 50000000) +
    " · combined implied value " + moneyShort(totalImplied) +
    " · “records no token” means the snapshot records none, not that none exists.";
  renderLive();
  refresh();
  var initialSlug = location.hash.replace(/^#/, "");
  if (initialSlug) openDetail(initialSlug);
})();

// Second pass note: the sandbox never writes back to board.json. It only
// re-ranks the rows already on the page, so a reader can feel how much of
// the ranking is TVL and how much is growth, without touching the entry's
// published numbers.
