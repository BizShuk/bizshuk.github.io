# SparseTable (稀疏表)

## 實作方式 (Implementation)

使用倍增動態規劃預處理 `st[i][k]` 表示從 `i` 開始長度 `2^k` 區間的最值.

## 作用與解決的問題 (Purpose & Problems Solved)

針對靜態陣列 (無修改) 進行 O(1) 區間最值查詢 (RMQ) 或 GCD 查詢.

## 時間與空間複雜度 (Complexity)

預處理 O(N log N), 查詢 O(1), 空間 O(N log N).

## 實作參照 (Code Reference)

- [pkg/data_structure/sparse_table.go](../../../../pkg/data_structure/sparse_table.go)

## 相關題目 (Questions)

- 尚無對應題目
