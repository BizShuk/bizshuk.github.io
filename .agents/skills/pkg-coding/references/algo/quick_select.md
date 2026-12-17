# QuickSelector (快速選擇)

## 實作方式 (Implementation)

借鏡快速排序的 Partition 劃分, 僅遞迴包含第 K 小/大元素的一側.

## 作用與解決的問題 (Purpose & Problems Solved)

在未排序陣列中線性期望時間找出第 K 小/大元素 (Top-K).

## 時間與空間複雜度 (Complexity)

期望時間 O(N), 最壞 O(N^2), 空間 O(1) 原地.

## 實作參照 (Code Reference)

- [pkg/algo/search/quick_select.go](../../../../pkg/algo/search/quick_select.go)

## 相關題目 (Questions)

- 尚無對應題目
