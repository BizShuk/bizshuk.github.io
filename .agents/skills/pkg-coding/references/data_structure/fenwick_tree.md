# FenwickTree / BIT (樹狀數組)

## 實作方式 (Implementation)

利用二進位最低位元 `lowbit(x) = x & (-x)` 在陣列中維護前綴區間和.

## 作用與解決的問題 (Purpose & Problems Solved)

比線段樹更輕量地處理單點更新與前綴和/區間和查詢, 以及逆序對計數.

## 時間與空間複雜度 (Complexity)

建樹 O(N), 單點更新與前綴查詢 O(log N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/fenwick_tree.go](../../../../pkg/data_structure/fenwick_tree.go)

## 相關題目 (Questions)

- 尚無對應題目
