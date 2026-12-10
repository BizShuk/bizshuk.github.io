---
platform: general
level: medium
number: LC-122
time_complexity: easy O(2^N) -> hard O(N)
space_complexity: easy O(N) -> hard O(1)
---

# Buy and Sell Stock (Unlimited Transactions)

- Platform: general (interview question, no judge link), level: medium
- Same problem as LeetCode 122 "Best Time to Buy and Sell Stock II"
- Business analogy: a trader who may hold at most one share rides every uptrend and sits in cash through every downtrend.

## Problem

Given `prices[i]`, the price of one stock on day `i`, make as many transactions as you like, holding at most one share at a time. You must buy before you sell; buying and selling on the same day earns nothing. Return the maximum total profit.

```go
func MaxProfit(prices []int) int
func Trades(prices []int) []Trade // the buy/sell days that achieve MaxProfit
```

Constraints (assumed, typical for the question): `0 <= n <= 10^5`, `0 <= prices[i] <= 10^4`.

Worked example: `[7, 1, 5, 3, 8, 6]`

| Day    | 1   | 2            | 3           | 4            | 5           | 6   |
| ------ | --- | ------------ | ----------- | ------------ | ----------- | --- |
| Price  | 7   | 1            | 5           | 3            | 8           | 6   |
| Action | -   | buy (valley) | sell (peak) | buy (valley) | sell (peak) | -   |

Profit = (5 - 1) + (8 - 3) = 9.

### ⚠️ Note on the pasted example 5

The statement lists `[10, 1, 5, 8, 7, 12] -> 11` (buy at 1, sell at 12). Under the stated rules that is not optimal: buy at 1, sell at 8 (+7), buy at 7, sell at 12 (+5) gives `12`. No single rule reproduces all five examples (a cooldown rule gives 11 here but breaks examples 1 and 4), so the tests use the correct `12`.

## 解題口訣

> **口訣:** 無限次買賣不留戀回檔, 只要明天比今天貴就吃下正價差; 谷底買入, 峰頂賣出, 一趟線性掃描收齊所有上漲段.

## Data Structures

| Structure                  | Stores                                          | Why it fits                                                     | Cost          |
| -------------------------- | ----------------------------------------------- | --------------------------------------------------------------- | ------------- |
| `[]int` prices (read-only) | the price series                                | one left-to-right pass is enough; no lookup by value            | O(1) per step |
| `Trade` value              | buy day/price, sell day/price of one rising run | the answer is a list of disjoint rising runs; profit is derived | O(1)          |
| `RunScanner` cursor        | current index into prices                       | walks valley -> peak -> next valley without backtracking        | O(n) total    |

## Solving Direction

- Any profit from `buy i, sell j` equals the sum of day-to-day gains `p[k+1] - p[k]` for `k in [i, j)`.
- With unlimited transactions, take every positive daily gain and skip every negative one; no plan can beat collecting all positive gains.
- Grouping consecutive positive gains gives maximal rising runs: buy at each local minimum (valley), sell at the next local maximum (peak).
- The naive search over every buy/sell pairing (or recursion over hold/sell choices) is exponential; the greedy is one O(n) pass with O(1) extra space.

## Sub-problems

1. Represent one transaction and its profit -> `trade.go`, type `Trade`, `Profit()` O(1).
2. Split the series into maximal rising runs (valley, peak) -> `run_scanner.go`, type `RunScanner`, `Next()` amortised O(1), O(n) per full scan.
3. Sum the runs into the answer and expose the judge API -> `buy_and_sell_stock.go`, `MaxProfit` / `Trades`, O(n).

## Composition

`MaxProfit` and `Trades` build a `RunScanner` over prices and drain it; `MaxProfit` sums `Trade.Profit()`, `Trades` collects the trades. The scanner knows nothing about profit; `Trade` knows nothing about the series.

Variants swap one component:

- One transaction only (LeetCode 121): replace `RunScanner` with a min-so-far scanner.
- Cooldown / transaction fee (LeetCode 309 / 714): the greedy breaks; replace the scanner with a hold/cash state-machine DP.
- At most k transactions (LeetCode 188): merge runs (or DP over k); `Trade` is reused.

## Edge Cases

- empty series and a single day -> 0, no trades
- strictly decreasing -> 0
- strictly increasing -> one trade, first day to last day
- flat prices (all equal) -> 0, zero-gain days never open a trade
- plateau inside a rise (`1, 3, 3, 5`) -> one trade, not split by the flat step
- plateau at a valley or peak (`5, 1, 1, 4, 4, 2`)
- a sell day that is also the next buy day's neighbour (`1, 10, 2, 3`)
- large random input cross-checked against a hold/cash DP
