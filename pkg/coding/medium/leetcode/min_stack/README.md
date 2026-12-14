---
platform: leetcode
level: medium
number: LC-155
time_complexity: easy O(N) -> hard O(1)
space_complexity: easy O(N) -> hard O(N)
---

# Min Stack

LeetCode 155, medium, Stack / Data Structure Design. <https://leetcode.com/problems/min-stack/>. Companies: Tier 1 SG (Google, Meta, Amazon, ByteDance/TikTok, Grab, Stripe), Quant (Citadel, Optiver). Business analogy: 交易風控水位線追蹤器（Running Minimum Watermark Tracker）——每次寫入新報價或部位快照時，同步記錄截至該深度為止的歷史最低水位，回滾（Pop）時直接恢復上一層的水位快照，無需重新掃描整條歷史序列。

## Problem

Design a stack that supports `push`, `pop`, `top`, and retrieving the minimum element in constant `O(1)` time.

Implement the `MinStack` class/struct:

- `NewMinStack()` initializes the stack object.
- `Push(val int)` pushes the element `val` onto the stack.
- `Pop()` removes the element on the top of the stack.
- `Top() int` gets the top element of the stack.
- `GetMin() int` retrieves the minimum element in the stack.

You must implement a solution with `O(1)` time complexity for each function.

```go
func NewMinStack() *MinStack
func (stack *MinStack) Push(val int)
func (stack *MinStack) Pop()
func (stack *MinStack) Top() int
func (stack *MinStack) GetMin() int
```

Constraints:

- `-2^31 <= val <= 2^31 - 1`
- Methods `Pop`, `Top`, and `GetMin` will always be called on non-empty stacks.
- At most `3 * 10^4` calls will be made to `Push`, `Pop`, `Top`, and `GetMin`.

Example:

- `Push(-2)`, `Push(0)`, `Push(-3)`
- `GetMin()` -> `-3`
- `Pop()`
- `Top()` -> `0`
- `GetMin()` -> `-2`

```mermaid
flowchart TD
    Start["操作序列: Push(-2), Push(0), Push(-3)"] --> State1["Push(-2): value=[-2], min=[-2]"]
    State1 --> State2["Push(0): value=[-2, 0], min=[-2, -2]"]
    State2 --> State3["Push(-3): value=[-2, 0, -3], min=[-2, -2, -3]"]
    State3 --> Query1["GetMin() -> -3"]
    Query1 --> PopOp["Pop(): 兩堆疊同步彈出頂端 (-3)"]
    PopOp --> Query2["Top() -> 0, GetMin() -> -2"]
```

## 解題口訣

> **口訣:** 雙棧同步升降或單棧存對偶，每次壓棧順手記下「截至目前為止的最小值」，彈棧同步退回上一層水位，四個操作全數嚴格 O(1)。

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `valueStack []int` | 實際推入的原始元素序列 | 支援標準 LIFO `Push` / `Pop` / `Top` | `O(1)` time, `O(N)` space |
| `minStack []int` | 每個深度對應的累積最小值 | 與 `valueStack` 保持相同長度，彈出時自動恢復上一深度的最小值 | `O(1)` time, `O(N)` space |

## Solving Direction

- **不變量 (Invariant)**：在任何時刻，`len(minStack) == len(valueStack)`，且 `minStack[idx]` 恆等於 `min(valueStack[0..idx])`。
- **推入策略 (`Push`)**：將 `val` 推入 `valueStack`；計算 `currentMin = min(val, minStack[top])`（若為空則為 `val`），並同步推入 `minStack`。
- **彈出策略 (`Pop`)**：同時縮減 `valueStack` 與 `minStack` 的尾端，無需任何比較或重算。
- **空間優化變體**：若重複最小值很多，可僅在 `val <= minStack[top]` 時才推入 `minStack`（或使用單一結構體切片 `[]stackNode{value, minSoFar}` 提升 CPU cache locality）。

## Sub-problems

1. 維護原始值與對應深度的累積最小值 -> `min_stack.go` (`MinStack`), 所有操作 `O(1)`。
2. 整合示例與邊界驗證 -> `main.go` (`Example_integration`) 與 `min_stack_test.go`。

## Composition

```mermaid
flowchart LR
    Caller["Client"] --> MinStack["MinStack"]
    MinStack --> ValueStack["valueStack []int"]
    MinStack --> RunningMinStack["minStack []int"]
```

## Edge Cases

- 重複出現相同最小值：例如連續 `Push(0), Push(1), Push(0)`，彈出最後一個 `0` 後 `GetMin()` 仍須回傳 `0`。
- 極端整數邊界：`math.MinInt32` (`-2^31`) 與 `math.MaxInt32` (`2^31 - 1`) 不應因差值編碼而發生整數溢位（使用雙棧或 `(val, minSoFar)` 可完全避免溢位）。
- 彈空後重新推入：清空調度後再 `Push` 新元素，`minStack` 須以新元素重新初始化最小值。
