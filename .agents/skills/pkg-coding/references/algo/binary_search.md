# BinarySearcher (二分搜尋)

## 實作方式 (Implementation)

在具有單調性的有序區間中取中點 `mid`, 每次將搜尋範圍折半.

## 作用與解決的問題 (Purpose & Problems Solved)

快速定位目標值、上下界 (Lower/Upper Bound) 或對答案進行二分猜值.

## 時間與空間複雜度 (Complexity)

時間 O(log N), 空間 O(1).

## 實作參照 (Code Reference)

- [pkg/algo/search/binary_search.go](../../../../pkg/algo/search/binary_search.go)

## 相關題目 (Questions)

- [medium/leetcode/search_in_rotated_sorted_array/index.html](../../../../medium/leetcode/search_in_rotated_sorted_array/index.html)
