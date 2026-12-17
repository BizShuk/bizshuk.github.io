# MinimumSpanningForest (最小生成森林)

## 實作方式 (Implementation)

對非連通圖的每個連通分量分別執行 MST 演算法並支援森林分割.

## 作用與解決的問題 (Purpose & Problems Solved)

計算非連通圖的最小生成森林總權重與各分量樹結構.

## 時間與空間複雜度 (Complexity)

時間 O(E log E), 空間 O(V + E).

## 實作參照 (Code Reference)

- [pkg/algo/graph/msf.go](../../../../pkg/algo/graph/msf.go)

## 相關題目 (Questions)

- 尚無對應題目
