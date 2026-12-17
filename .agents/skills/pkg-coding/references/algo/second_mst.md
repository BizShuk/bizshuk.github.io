# SecondMST (次小生成樹)

## 實作方式 (Implementation)

先求得 MST, 再枚舉非樹邊替換對應路徑上的最大樹邊以找出次小總權重.

## 作用與解決的問題 (Purpose & Problems Solved)

求解嚴格或非嚴格次小生成樹問題.

## 時間與空間複雜度 (Complexity)

時間 O(E log E + V^2) 或搭配 LCA O(E log V), 空間 O(V + E).

## 實作參照 (Code Reference)

- [pkg/algo/graph/second_mst.go](../../../../pkg/algo/graph/second_mst.go)

## 相關題目 (Questions)

- 尚無對應題目
