---
platform: leetcode
level: medium
company: meta
number: LC-1249
time_complexity: O(N)
space_complexity: O(N)
---

# Minimum Remove to Make Valid Parentheses

- Business analogy: Sanitize an expression string by stripping the fewest possible unbalanced parentheses while preserving all valid pairs and letters.

## Problem

Given a string `input` consisting of `'('`, `')'`, and lowercase English letters, remove the minimum number of parentheses so that the remaining string has balanced parentheses.

- **Conditions**:
  - Letters must remain in their original relative order.
  - An empty string `""` or a string with only lowercase letters is valid.
  - If multiple valid strings exist with the same minimum removals, any one is accepted.
- **Flow**:
  1. Scan `input` left-to-right with `openStack` storing indices of unmatched `'('`.
  2. On `'('`, push index to `openStack`; on `')'`, pop `openStack` if non-empty, otherwise mark `removeMask[idx] = true`.
  3. After the scan, mark all remaining indices in `openStack` in `removeMask`.
  4. Build the result string skipping all indices where `removeMask[idx]` is `true`.
- **What It Looks For**: Any valid string obtained by removing the minimum number of parentheses.

### Signature

```go
func MinRemoveToMakeValid(input string) string
```

### Constraints

- $1 \le \text{len}(\text{input}) \le 10^5$
- `input[i]` is `'('`, `')'`, or a lowercase English letter.

### Worked Example

Input: `input = "lee(t(c)o)de)"`

```mermaid
flowchart LR
    S1["'(' at 3, 5 pushed; ')' at 7, 9 pop them"] --> S2["')' at 12: stack empty -> mark removeMask[12]=true"]
    S2 --> Build["Rebuild skipping idx 12 -> 'lee(t(c)o)de'"]
```

- Output: `"lee(t(c)o)de"`.

## 解題口訣

> **口訣:** 左到右掃描用 stack 記未配對 `'('` 索引, 遇 `')'` 時 stack 空就標記刪除; 掃完後把 stack 殘留的 `'('` 也標記刪除, 最後重建字串.

## Sub-problems

1. Stack Unmatched Parenthesis Marker -> `min_remove.go` (`MinRemoveToMakeValid`), $O(N)$ time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `openStack` | `[]int` unmatched `'('` indices | identifies unmatched opening parens in one pass | $O(N)$ space |
| `removeMask` | `[]bool` | marks invalid indices for $O(N)$ rebuild | $O(N)$ space |

## Solving Direction

- Any `')'` without a preceding unmatched `'('` must be removed; any `'('` never closed by the end must also be removed.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["MinRemoveToMakeValid"]
    Entry --> Stack["openStack []int"]
    Entry --> Mask["removeMask []bool"]
```

## Edge Cases

- All invalid parentheses `"))(("`: returns `""`.
- Already valid string: returns unchanged string.
