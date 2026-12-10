---
platform: leetcode
level: medium
company: visa
number: LC-3043
time_complexity: easy O(M x N x log V) -> hard O((M + N) x log₁₀ V)
space_complexity: O(M x log₁₀ V)
---

# Find the Length of the Longest Common Prefix

- Company: visa (CodeSignal OA / Technical Assessment), platform: leetcode, number: LC-3043, level: medium
- Business analogy: In global card issuance and clearing networks (e.g. Visa BIN / IIN routing tables), payments are routed based on prefix matching against financial institution routing ranges. When reconciling transaction feeds between a local issuing bank's card portfolio (`arr1`) and an acquiring network's routing directory (`arr2`), we need to identify the maximum depth of common decimal prefix matching between any pair of account ranges to select the most granular clearing tier.

## Problem

You are given two arrays with positive integers `arr1` and `arr2`.

A prefix of a positive integer is an integer formed by one or more of its digits, starting from its leftmost (highest) digit. For example, `123` is a prefix of the integer `12345`, while `234` is not.

A **common prefix** of two integers $a$ and $b$ is an integer that is a prefix of both $a$ and $b$.

Return the **length of the longest common prefix** between all pairs `(x, y)` such that $x \in \text{arr1}$ and $y \in \text{arr2}$. If no common prefix exists between any pairs, return `0`.

```go
func FindLongestCommonPrefix(arr1 []int, arr2 []int) int
```

### Constraints
- $1 \le \text{len(arr1)}, \text{len(arr2)} \le 5 \times 10^4$
- $1 \le \text{arr1}[i], \text{arr2}[i] \le 10^8$

### Architecture & Routing Diagram

```mermaid
flowchart TD
    subgraph Build["Stage 1: Ingest arr1 into Digit Trie"]
        A1["arr1: [1, 10, 100]"] --> Parse1["Extract Decimal Digits (Left-to-Right)"]
        Parse1 --> TrieRoot["DigitTrie Root"]
        TrieRoot --> Branch1["'1' -> '0' -> '0'"]
    end

    subgraph Query["Stage 2: Probe arr2 against Digit Trie"]
        A2["arr2: [1000]"] --> Parse2["Extract Decimal Digits for y in arr2"]
        Parse2 --> Traverse["Traverse Trie matching highest digits"]
        Traverse --> MaxLen["Track and return Global Maximum Length = 3"]
    end

    Build --> Query
```

### Worked Example: `arr1 = [1, 10, 100]`, `arr2 = [1000]`

- Pair `(1, 1000)`: common prefix is `"1"`, length = 1.
- Pair `(10, 1000)`: common prefix is `"10"`, length = 2.
- Pair `(100, 1000)`: common prefix is `"100"`, length = 3.
- Longest common prefix length across all pairs = 3.

## 解題口訣

> **口訣:** 先把 `arr1` 每個數字從高位到低位拆成十進位字元建入 Digit Trie, 再拿 `arr2` 逐字走訪 Trie 比對最大深度, 即為最長共同前綴長度.
