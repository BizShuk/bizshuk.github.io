# Boruvka (最小生成樹)

## 實作方式 (Implementation)

每輪為每個連通分量同時找出連向外部的最小權重邊並合併, 直到只剩單一分量.

## 作用與解決的問題 (Purpose & Problems Solved)

建構最小生成樹 (MST), 適合平行化與分散式圖計算.

## 時間與空間複雜度 (Complexity)

時間 O(E log V), 空間 O(V + E).

## 實作參照 (Code Reference)

- [pkg/algo/graph/boruvka.go](../../../../pkg/algo/graph/boruvka.go)

## 相關題目 (Questions)

- 尚無對應題目
