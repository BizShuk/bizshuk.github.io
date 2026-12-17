# HeapSorter (堆積排序)

## 實作方式 (Implementation)

先將陣列原地建為 MaxHeap, 再反覆將堆頂最大值交換至陣列尾端並調整堆.

## 作用與解決的問題 (Purpose & Problems Solved)

提供最壞情況仍為 O(N log N) 的原地排序.

## 時間與空間複雜度 (Complexity)

時間 O(N log N), 空間 O(1).

## 實作參照 (Code Reference)

- [pkg/algo/sort/heap_sort.go](../../../../pkg/algo/sort/heap_sort.go)

## 相關題目 (Questions)

- 尚無對應題目
