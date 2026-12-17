# MaxHeap (最大堆積)

## 實作方式 (Implementation)

以陣列實作完全二元樹並搭配 `container/heap`, 維持父節點大於等於子節點.

## 作用與解決的問題 (Purpose & Problems Solved)

動態維護集合中的最大值, 用於 Top-K 小元素、模擬每次取最大值的貪心問題.

## 時間與空間複雜度 (Complexity)

取最大值 O(1), 插入與彈出 O(log N), 建堆 O(N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/max_heap.go](../../../../pkg/data_structure/max_heap.go)

## 相關題目 (Questions)

- [easy/leetcode/last_stone_weight/index.html](../../../../easy/leetcode/last_stone_weight/index.html)
