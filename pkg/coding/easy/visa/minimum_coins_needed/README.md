---
platform: general
level: easy
company: visa
number: CC-MINCOINSREQ
time_complexity: easy O(1) -> hard O(1)
space_complexity: easy O(1) -> hard O(1)
---

# Minimum Coins Needed

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment), platform: general, number: CC-MINCOINSREQ, level: easy
- Business analogy: In an automated point-of-sale (POS) terminal or automated cash dispenser, customers can receive cash-back withdrawals using high-denomination $10 notes and $1 physical coins. To minimize the weight and volume of metal coins dispensed, the terminal always dispenses as many $10 notes as possible and uses $1 coins exclusively for the remaining fractional balance. The objective is to calculate the minimum number of $1 coins required to dispense an exact target amount.

## Problem

In Chefland currency, there are only two denominations:
1. Notes worth 10 rupees each.
2. Coins worth 1 rupee each.

Given a non-negative integer `targetAmount` representing the total amount Chef needs to pay, determine the **minimum number of 1-rupee coins** needed to make the exact payment.

```go
func MinimumCoinsNeeded(targetAmount int) int
```

### Constraints

- $0 \le \text{targetAmount} \le 10^9$

### Architecture & Payout Flow

```mermaid
flowchart TD
    Start["Target Amount (e.g. 53)"] --> Splitter["Denomination Calculator"]
    Splitter --> Notes["Notes Issued: 53 / 10 = 5 x 10-rupee notes"]
    Splitter --> Coins["Coins Issued: 53 % 10 = 3 x 1-rupee coins"]
    Coins --> Result["Minimum Coins Needed = 3"]
```

### Worked Example

- `targetAmount = 53`:
  - 5 notes of 10 rupees cover 50 rupees.
  - Remaining 3 rupees must be covered by three 1-rupee coins.
  - Output: `3`.

- `targetAmount = 100`:
  - 10 notes of 10 rupees cover 100 rupees.
  - Remaining 0 rupees.
  - Output: `0`.

## 解題口訣

> **口訣:** 因為 10 元紙鈔是 1 元硬幣的整倍數, 貪心盡量換成 10 元紙鈔即可最小化硬幣數, 答案直接是 targetAmount % 10.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `DenominationCalculator` | Note value denomination (10) | Encapsulates currency payout policy and modulo arithmetic | $O(1)$ time, $O(1)$ space |

## Solving Direction

- The problem asks for the minimum count of *coins* (1-rupee units), not total currency pieces.
- Every 10-rupee note eliminates ten 1-rupee coins.
- Because 10 is a strict multiple of 1, greedily maximizing the 10-rupee notes is strictly optimal.
- The remainder `targetAmount % 10` is invariant and directly yields the minimal coin count in $O(1)$ time and $O(1)$ auxiliary space.

## Sub-problems

1. Currency payout calculation -> `coin_calculator.go` (`DenominationCalculator`), $O(1)$ time, $O(1)$ space.
2. Entry point exposing judge API -> `minimum_coins_needed.go` (`MinimumCoinsNeeded`), $O(1)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["MinimumCoinsNeeded (Entry Point)"]
    Entry --> Calc["DenominationCalculator.CalculateCoins"]
    Calc --> Output["Coins Count (targetAmount % noteDenomination)"]
```

## Edge Cases

- `targetAmount = 0`: 0 coins required.
- `targetAmount < 10` (e.g. 9): all paid with coins, output = 9.
- Exact multiple of 10 (e.g. 100): 0 coins needed.
- Large value ($10^9 + 7$): modulo arithmetic handles $10^9$ without integer overflow in $O(1)$.
