---
platform: leetcode
level: easy
number: LC-232
time_complexity: easy O(N) -> hard O(1) amortized
space_complexity: easy O(N) -> hard O(N)
---

# Implement Queue using Stacks

LeetCode 232, easy, Stack / Two-Stack Design. <https://leetcode.com/problems/implement-queue-using-stacks/>. Companies: Tier 1 SG (Amazon, Google, Meta, Apple). Business analogy: 雙緩衝收發信箱轉運站（Two-Buffer Ingest/Dispatch Relay）——寫入端只管快速堆入收件箱（`inStack`），只有當發件箱（`outStack`）完全清空時，才將整批收件箱內容一次性反轉倒入發件箱，使每筆資料最多只搬運一次，達到均攤 `O(1)` 吞吐量。

## Problem

Implement a first-in-first-out (FIFO) queue using only two stacks. The implemented queue should support all the functions of a normal queue (`push`, `pop`, `peek`, and `empty`).

Implement the `MyQueue` struct:

- `NewMyQueue()` initializes the queue object.
- `Push(value int)` pushes element `value` to the back of the queue.
- `Pop() int` removes the element from the front of the queue and returns it.
- `Peek() int` returns the element at the front of the queue.
- `Empty() bool` returns `true` if the queue is empty, `false` otherwise.

Notes:

- You must use only standard operations of a stack, which means only push to top, peek/pop from top, size, and is empty operations are valid.

```go
func NewMyQueue() *MyQueue
func (queue *MyQueue) Push(value int)
func (queue *MyQueue) Pop() int
func (queue *MyQueue) Peek() int
func (queue *MyQueue) Empty() bool
```

Constraints:

- `1 <= value <= 9`
- At most `100` calls will be made to `Push`, `Pop`, `Peek`, and `Empty`.
- All the calls to `Pop` and `Peek` are valid.

Example:

- `Push(1)`, `Push(2)`
- `Peek()` -> `1`
- `Pop()` -> `1`
- `Empty()` -> `false`

```mermaid
flowchart TD
    PushOp["Push(1), Push(2) -> inStack: [1, 2], outStack: []"] --> CheckOut{"outStack 是否為空?"}
    CheckOut -->|Yes (Peek/Pop 觸發)| Transfer["逐一從 inStack 彈出並推入 outStack"]
    Transfer --> Reversed["inStack: [], outStack: [2, 1] (頂端為 1)"]
    Reversed --> PopOp["Pop() / Peek() 直接讀取 outStack 頂端 -> 1"]
    CheckOut -->|No| DirectPop["直接從 outStack 頂端讀取，無需搬移"]
```

## 解題口訣

> **口訣:** 進棧只管往 `inStack` 堆，出棧與偷看只從 `outStack` 取；唯有 `outStack` 見底時，才把 `inStack` 整批倒過去反轉順序，每個元素最多搬一次均攤 O(1)。

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `inStack []int` | 新推入尚未反轉的元素 | `Push` 直接附加於頂端，不干擾正在讀取的隊頭順序 | `O(1)` time, `O(N)` space |
| `outStack []int` | 已反轉成 FIFO 順序的待出隊元素 | 棧頂即為隊頭，支援 `O(1)` `Peek` 與 `Pop` | 均攤 `O(1)` time, `O(N)` space |

## Solving Direction

- **不變量 (Invariant)**：將 `outStack` 由頂到底接上 `inStack` 由底到頂，即為完整的 FIFO 隊列順序。
- **延遲搬移 (Lazy Transfer)**：`transferIfNeeded()` 僅在 `len(outStack) == 0` 時將 `inStack` 元素逐一 `pop` 並 `push` 至 `outStack`。
- **均攤分析 (Amortized Analysis)**：每個元素最多經歷「推入 `inStack` -> 搬移至 `outStack` -> 從 `outStack` 彈出」三次基本操作，故單次操作均攤時間複雜度為 `O(1)`。

## Sub-problems

1. 雙棧懶搬移與 FIFO 順序維護 -> `my_queue.go` (`MyQueue`), 均攤 `O(1)`。
2. 整合示例與邊界驗證 -> `main.go` (`Example_integration`) 與 `my_queue_test.go`。

## Composition

```mermaid
flowchart LR
    Caller["Client"] --> MyQueue["MyQueue"]
    MyQueue --> InStack["inStack []int (Write Buffer)"]
    MyQueue --> OutStack["outStack []int (Read Buffer)"]
    InStack -->|transferIfNeeded when outStack empty| OutStack
```

## Edge Cases

- 交錯寫讀：在 `outStack` 尚未清空前連續 `Push` 新元素，絕對不可提早搬移，否則會破壞 FIFO 順序。
- 空隊列檢查：`Empty()` 必須同時確認 `len(inStack) == 0 && len(outStack) == 0`。
- 單元素進出一輪：`Push(1)` -> `Pop()` -> `Empty()` 須回傳 `true`。
