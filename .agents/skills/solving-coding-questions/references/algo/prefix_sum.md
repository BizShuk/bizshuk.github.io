# PrefixSum (前綴和)

## 實作方式 (Implementation)

預先計算 `prefix[i]` 為前 `i` 個元素的總和 (可擴展至二維與 HashMap 計數).

## 作用與解決的問題 (Purpose & Problems Solved)

以 O(1) 時間回答靜態陣列的任意區間和查詢, 或統計滿足特定和的子陣列數.

## 時間與空間複雜度 (Complexity)

預處理 O(N), 單次查詢 O(1), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/algo/prefix/prefix_sum.go](../../../../pkg/algo/prefix/prefix_sum.go)

## 相關題目 (Questions)

- [hard/leetcode/continuous_subarray_sum/index.html](../../../../hard/leetcode/continuous_subarray_sum/index.html)
