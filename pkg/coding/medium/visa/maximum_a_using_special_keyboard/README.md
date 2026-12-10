---
platform: leetcode
level: medium
company: visa
number: LC-651
time_complexity: easy O(3^N) -> medium O(N^2) -> hard O(N)
space_complexity: easy O(N) -> hard O(N)
---

# Maximum A Using Special Keyboard

- Company: visa (CodeChef Visa Interview Questions / Technical Assessment, Rating 1650), platform: leetcode, number: LC-651, level: medium
- Business analogy: In load-testing and synthetic authorization transaction benchmarking, automated script generators produce high-volume test payloads under strict rate-limiting limits (e.g. maximum $N$ command keystrokes on an operator terminal). Using single payload writes (`'A'`), full stream selection (`Ctrl-A`), memory buffer copy (`Ctrl-C`), and bulk stream insertion (`Ctrl-V`), the test harness must maximize total transactions produced to saturate payment gateway clearing pipelines.

## Problem

Imagine you have a special keyboard with the following four keys:

1. **Key 1 (A)**: Print one `'A'` on the screen.
2. **Key 2 (Ctrl-A)**: Select all the screen text.
3. **Key 3 (Ctrl-C)**: Copy the selected text to buffer.
4. **Key 4 (Ctrl-V)**: Print buffer content on screen appending to existing text.

Given an integer `keystrokeCount`, return the **maximum number of `'A'` characters** you can print on the screen using at most `keystrokeCount` keystrokes.

```go
func MaxA(keystrokeCount int) int
```

### Constraints

- $1 \le \text{keystrokeCount} \le 50$

### Architecture & Keystroke Multiplication Sequence

```mermaid
flowchart LR
    subgraph StepJ["Step j: Buffer Preparation"]
        Screen["Screen has dp[j] 'A's"]
        CA["Key 2: Ctrl-A (Select All)"]
        CC["Key 3: Ctrl-C (Copy Buffer)"]
        Screen --> CA --> CC
    end
    subgraph Pastes["Remaining (N - j - 2) Keystrokes"]
        CV1["Key 4: Ctrl-V"]
        CV2["Key 4: Ctrl-V"]
        CVK["Key 4: Ctrl-V ..."]
        CV1 --> CV2 --> CVK
    end
    StepJ --> Pastes
    Pastes --> Result["Total = dp[j] x (N - j - 1)"]
```

### Worked Examples

- `keystrokeCount = 3`:
  - Press `'A'`, `'A'`, `'A'`.
  - Output: `3`.

- `keystrokeCount = 7`:
  - Keystrokes: `A, A, A, Ctrl-A, Ctrl-C, Ctrl-V, Ctrl-V`.
  - Step 3 has 3 `'A'`s. `Ctrl-A` + `Ctrl-C` (2 keystrokes). Two `Ctrl-V` pastes double and triple the buffer.
  - Total = $3 \times (7 - 3 - 1) = 3 \times 3 = 9$.
  - Output: `9`.

## 解題口訣

> **口訣:** 鍵數 `<= 6` 直接單按 `'A'` 最優; 超過 6 次時枚舉最後一次全選複製的斷點 `j` (留 2 鍵 `Ctrl-A`/`Ctrl-C` 其餘全貼上), 取 `dp[j] * (i - j - 1)` 最大值.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `SpecialKeyboardPlanner` | `dp []int` table of size $N+1$ | Stores maximum achievable characters for every intermediate keystroke count | $O(N^2)$ time, $O(N)$ space |

## Solving Direction

- For `keystrokeCount <= 6`, the overhead of copying (2 keystrokes: `Ctrl-A`, `Ctrl-C`) cannot overcome sequential single `'A'` presses. Thus, `dp[i] = i` for $1 \le i \le 6$.
- For `i > 6`, every optimal sequence ends with a series of `Ctrl-V` paste operations following a copy breakpoint at step `breakpointIndex` ($1 \le \text{breakpointIndex} \le i - 3$).
- At `breakpointIndex`, we have `dp[breakpointIndex]` characters on screen.
- We spend 2 keystrokes (`Ctrl-A` and `Ctrl-C`) copying this text.
- The remaining $i - \text{breakpointIndex} - 2$ keystrokes are spent on `Ctrl-V`.
- Each paste adds `dp[breakpointIndex]` characters to the existing text, yielding a total multiplier of:
  $$1 + (i - \text{breakpointIndex} - 2) = i - \text{breakpointIndex} - 1$$
- Hence the recurrence relation is:
  $$\text{dp}[i] = \max_{1 \le j \le i-3} \left( \text{dp}[j] \times (i - j - 1) \right)$$
- Since $N \le 50$, the $O(N^2)$ DP executes instantaneously in $< 1\text{ms}$. Furthermore, observing that the optimal breakpoint is always within the last 4 to 5 steps allows reducing time to $O(N)$.

## Sub-problems

1. Dynamic programming multiplier solver -> `special_keyboard_planner.go` (`SpecialKeyboardPlanner`), $O(N^2)$ time, $O(N)$ space.
2. Entry point exposing judge API -> `maximum_a_using_special_keyboard.go` (`MaxA`), $O(N^2)$.

## Composition

```mermaid
flowchart TD
    Client["Client / Judge API"] --> Entry["MaxA (Entry Point)"]
    Entry --> Planner["SpecialKeyboardPlanner.ComputeMaxA"]
    Planner --> BaseCheck{"keystrokeCount <= 6?"}
    BaseCheck -->|Yes| BaseReturn["Return keystrokeCount"]
    BaseCheck -->|No| DPLoop["Iterate i from 7 to N, testing breakpoints j"]
    DPLoop --> Table["dp[N] Maximum Yield"]
```

## Edge Cases

- `keystrokeCount = 1`: returns `1`.
- `keystrokeCount = 6`: returns `6`.
- `keystrokeCount = 7`: first point where copy-paste out-produces single typing ($9 > 7$).
- Maximum constraint `keystrokeCount = 50`: stays comfortably within standard 64-bit integer limits without integer overflow.
