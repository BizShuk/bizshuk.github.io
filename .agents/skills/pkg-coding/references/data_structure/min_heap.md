# MinHeap (最小堆積)

## 實作方式 (Implementation)

以陣列實作完全二元樹並搭配 `container/heap`, 維持父節點小於等於子節點.

## 作用與解決的問題 (Purpose & Problems Solved)

動態維護集合中的最小值, 用於 Top-K 大元素、多路合併與貪心排程.

## 時間與空間複雜度 (Complexity)

取最小值 O(1), 插入與彈出 O(log N), 建堆 O(N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/min_heap.go](../../../../pkg/data_structure/min_heap.go)

## 相關題目 (Questions)

- [hard/leetcode/minimum_cost_to_hire_k_workers/index.html](../../../../hard/leetcode/minimum_cost_to_hire_k_workers/index.html)
