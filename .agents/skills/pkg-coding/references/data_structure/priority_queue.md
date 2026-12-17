# PriorityQueue (優先佇列)

## 實作方式 (Implementation)

基於 Heap 封裝自訂比較器或優先權欄位的泛型/通用佇列.

## 作用與解決的問題 (Purpose & Problems Solved)

依任務優先權而非先進先出順序進行排程, 用於 Dijkstra、任務調度與事件模擬.

## 時間與空間複雜度 (Complexity)

Peek O(1), Push / Pop O(log N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/priority_queue.go](../../../../pkg/data_structure/priority_queue.go)

## 相關題目 (Questions)

- [medium/leetcode/task_scheduler/index.html](../../../../medium/leetcode/task_scheduler/index.html)
