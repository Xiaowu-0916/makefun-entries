#!/usr/bin/env python3
"""0/1 Knapsack Blitz: Fastest Solver Wins -- exact solver (make.fun).

Reads one batch of cases from /input/<id>.in (the only file in /input) and
writes one answer per case to /output/<id>.out. When /input is absent it
falls back to stdin/stdout, so the program is also runnable locally.

Input: T, then per case N W followed by N lines "weight value".
Output: one line per case, the maximum total value with total weight <= W.

Exact methods, dispatched per case (weights >= 1, values >= 0):
  * all usable items fit -> their total value
  * n <= 30 -> meet in the middle
  * n * W small -> DP over capacities (slice-comprehension inner loop)
  * n * sum(values) small -> DP over values (min weight per value)
  * otherwise -> Pareto-frontier DP
Only the Python 3.13 standard library is used.
"""

import os
import sys
from bisect import bisect_right
from collections import Counter


def capacity_dp(items, W):
    """Max value for each capacity; inner loop runs as a comprehension."""
    dp = [0] * (W + 1)
    for w, v in items:
        dp[w:] = [a if a > b else b
                  for a, b in zip(dp[w:], map(v.__add__, dp))]
    return dp[W]


def value_dp(items, W, sum_v):
    """Min weight for each exact total value; answer is the largest value
    whose min weight fits in W."""
    INF = 1 << 62
    dp = [INF] * (sum_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a < b else b
                  for a, b in zip(dp[v:], map(w.__add__, dp))]
    for val in range(sum_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    left = [(0, 0)]
    for w, v in items[:half]:
        left += [(a + w, b + v) for a, b in left if a + w <= W]
    right = [(0, 0)]
    for w, v in items[half:]:
        right += [(a + w, b + v) for a, b in right if a + w <= W]
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in left:
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            t = v + rv[i]
            if t > ans:
                ans = t
    return ans


def frontier_dp(items, W):
    """Pareto frontier of (weight, value) pairs, sorted by weight with
    strictly increasing values. Exact; used only as a fallback."""
    front = [(0, 0)]
    for w, v in items:
        cand = [(a + w, b + v) for a, b in front if a + w <= W]
        merged = []
        i = j = 0
        nf = len(front)
        nc = len(cand)
        while i < nf or j < nc:
            if j >= nc or (i < nf and front[i][0] <= cand[j][0]):
                pair = front[i]
                i += 1
            else:
                pair = cand[j]
                j += 1
            if merged and merged[-1][0] == pair[0]:
                if pair[1] > merged[-1][1]:
                    merged[-1] = pair
            else:
                merged.append(pair)
        front = []
        best = -1
        for pair in merged:
            if pair[1] > best:
                front.append(pair)
                best = pair[1]
    return front[-1][1]


def expand_counts(items):
    """Split k identical (w, v) items into O(log k) 0/1 pseudo-items."""
    out = []
    for (w, v), k in Counter(items).items():
        p = 1
        while k > 0:
            take = p if p < k else k
            out.append((w * take, v * take))
            k -= take
            p <<= 1
    return out


def solve_case(raw, W):
    base = 0
    items = []
    for w, v in raw:
        if v <= 0 or w > W:
            continue
        if w <= 0:
            base += v
            continue
        items.append((w, v))
    if not items:
        return base
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= W:
        return base + total_v
    # NOTE: single-item dominance pruning is NOT valid for 0/1 knapsack:
    # a lighter, more valuable item can still sit beside the item it
    # "dominates" in the optimum (e.g. (4,40) + (6,30) at W=10), so no
    # item is dropped on dominance grounds. Identical items are still
    # binary-split, which is exact.
    items = expand_counts(items)
    n = len(items)
    if n == 0:
        return base
    if n <= 30:
        return base + meet_in_middle(items, W)
    sum_v = 0
    for _, v in items:
        sum_v += v
    cost_cap = n * W
    cost_val = n * sum_v
    if cost_cap <= 2000000 and cost_cap <= cost_val:
        return base + capacity_dp(items, W)
    if cost_val <= 2000000:
        return base + value_dp(items, W, sum_v)
    if cost_cap <= 2000000:
        return base + capacity_dp(items, W)
    if cost_cap <= 20000000:
        return base + capacity_dp(items, W)
    if cost_val <= 20000000:
        return base + value_dp(items, W, sum_v)
    return base + frontier_dp(items, W)


def solve_all(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    idx = 1
    out = []
    for _ in range(t):
        n = nums[idx]
        W = nums[idx + 1]
        idx += 2
        raw = []
        for _ in range(n):
            raw.append((nums[idx], nums[idx + 1]))
            idx += 2
        out.append(str(solve_case(raw, W)))
    return "\n".join(out) + "\n"


def main():
    in_path = None
    out_path = None
    try:
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    except OSError:
        names = []
    if names:
        name = names[0]
        in_path = "/input/" + name
        out_path = "/output/" + name[:-3] + ".out"
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
    result = solve_all(data)
    if out_path is not None:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w") as f:
            f.write(result)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
