---
platform: leetcode
level: medium
number: LC-621
time_complexity: easy O(Time x 26) -> hard O(TotalCycles)
space_complexity: easy O(1) -> hard O(1)
---

# Task Scheduler

LeetCode 621, medium, Heap / Priority Queue + Queue. <https://leetcode.com/problems/task-scheduler/>. Business analogy: 附帶冷卻週期的 CPU / 雲端批次工作調度器（CPU Task Cooldown Scheduler）——同一種類的重型任務在執行後必須進入固定的散熱/冷卻時間 `cooldownInterval`，調度核心在每個時鐘週期必須貪婪挑選當前可行且剩餘次數最多的任務執行；若所有未完成任務皆在冷卻中，CPU 只能進入閒置（IDLE）週期等待冷卻解鎖。

## Problem

You are given an array of CPU `tasks`, each represented by an uppercase English character, and a cooling interval `cooldownInterval`.

Each task takes 1 unit of time to execute. Between two executions of the same task, there must be at least `cooldownInterval` units of time during which the CPU can either execute different tasks or remain idle.

Return the minimum units of time required to complete all tasks.

```go
func LeastInterval(tasks []byte, cooldownInterval int) int
```

Constraints:
- `1 <= len(tasks) <= 10^4`
- `tasks[i]` is an uppercase English letter (`'A'` through `'Z'`).
- `0 <= cooldownInterval <= 100`

Example 1: `tasks = ["A","A","A","B","B","B"], cooldownInterval = 2`
- Output: `8` (Execution sequence: `A -> B -> idle -> A -> B -> idle -> A -> B`)

```mermaid
sequenceDiagram
    autonumber
    participant CPU as CPU Dispatcher
    participant Heap as MaxHeap (Available Frequencies)
    participant Cooldown as Cooldown Queue (Ready Timestamps)

    Note over CPU,Cooldown: Cycle 1: Task A executed
    CPU->>Heap: Pop max frequency (A: 3)
    CPU->>Cooldown: Push cooling task (A: 2, ready at cycle 4)
    Note over CPU,Cooldown: Cycle 2: Task B executed
    CPU->>Heap: Pop max frequency (B: 3)
    CPU->>Cooldown: Push cooling task (B: 2, ready at cycle 5)
    Note over CPU,Cooldown: Cycle 3: Heap empty -> IDLE
    Note over CPU,Cooldown: Cycle 4: Cycle == 4 -> A cools down!
    Cooldown->>Heap: A (count 2) re-enqueued to Heap
    CPU->>Heap: Pop max frequency (A: 2)
```

## 解題口訣

> **口訣:** 每個週期先把冷卻到期的任務從 FIFO 佇列放回 MaxHeap, 再貪婪挑剩餘次數最多者執行; Heap 為空就 IDLE, 未歸零則推入冷卻等解鎖.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `ds.MaxHeap[int]` | 當前未在冷卻期、立即可執行的任務剩餘頻次 | 貪婪排程的核心是優先執行剩餘數量最多的任務，以最大化稀釋冷卻空窗 | 元素至多 26 個，每次操作 `O(log 26) ~ O(1)` |
| `cooldownTask` | `{remainingCount: int, readyCycle: int}` | 記錄正在冷卻的任務之剩餘次數與可釋放之週期時間戳 | `O(1)` space |
| `cooldownTracker` | FIFO 隊列維護冷卻中任務 | 任務釋放時間具嚴格單調遞增性，先進先出檢查即可 | 入隊出隊 `O(1)` |

## Solving Direction

- **不變量 (Invariant)**：在每個時鐘週期 `currentCycle` 開始時，所有 `readyCycle <= currentCycle` 的冷卻任務皆已回填至 MaxHeap；MaxHeap 的頂部始終是當前可用任務中頻次最高的。
- **貪婪決策**：
  1. 檢查冷卻隊列頭部，若已冷卻完成則彈出並 Push 回 MaxHeap。
  2. 若 MaxHeap 內有任務，彈出頻次最高者，扣減 1。若剩餘次數大於 0，計算解鎖時鐘 `currentCycle + cooldownInterval + 1` 並推入冷卻隊列。
  3. 若 MaxHeap 為空，表示當前週期無法調度任何任務，CPU 執行 IDLE。
  4. 時間推進 `currentCycle++`。
- **終止條件**：MaxHeap 與冷卻隊列皆為空。
- 總時間複雜度為 `O(TotalCycles)`，由於字元集限制在 26 個英文字母，輔助空間為 `O(1)`。

## Sub-problems

1. 冷卻狀態維護與時序解鎖 -> `cooldown_tracker.go` (`cooldownTracker`), `O(1)` 每週期。
2. 任務調度排程核心 -> `scheduler.go` (`TaskScheduler.Schedule`), 總時長 `O(TotalCycles)`。
3. 進入點封裝 -> `task_scheduler.go` (`LeastInterval`).
4. 示例展示 -> `example.go` (`Example_integration`).

## Composition

```mermaid
flowchart TD
    LeastInterval --> TaskScheduler
    TaskScheduler --> MaxHeap["ds.MaxHeap[int]<br/>(Active Tasks)"]
    TaskScheduler --> CooldownTracker["cooldownTracker<br/>(FIFO Cooldown Queue)"]
    TaskScheduler -.->|Execute & Cool down| CooldownTracker
    CooldownTracker -.->|Release when ready| MaxHeap
```

## Edge Cases

- 冷卻間隔為 0 (`cooldownInterval == 0`)：無需任何等待，耗時直接等於任務總數 `len(tasks)`。
- 所有任務種類皆不相同：例如 `[A, B, C, D, E]`，永遠無須冷卻。
- 單一種類任務多次重複：例如 `[A, A, A], cooldown = 2` -> 需嚴格等待 `A -> idle -> idle -> A -> idle -> idle -> A`，耗時 7。
- 任務種類豐富足以填滿冷卻間隔。
