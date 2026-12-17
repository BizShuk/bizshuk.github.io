# SegmentTree (線段樹)

## 實作方式 (Implementation)

以大小為 4N 的陣列建立二元樹, 每個節點維護對應區間的聚合值 (和/最值), 可搭配 Lazy Propagation.

## 作用與解決的問題 (Purpose & Problems Solved)

解決動態陣列的單點/區間修改與區間查詢 (Range Sum / RMQ) 問題.

## 時間與空間複雜度 (Complexity)

建樹 O(N), 單次查詢與更新 O(log N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/segment_tree.go](../../../../pkg/data_structure/segment_tree.go)

## 相關題目 (Questions)

- 尚無對應題目
