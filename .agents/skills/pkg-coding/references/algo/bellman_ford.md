# BellmanFord (負權單源最短路徑)

## 實作方式 (Implementation)

對所有邊進行 V-1 輪鬆弛操作, 第 V 輪若仍可鬆弛則代表存在負權環.

## 作用與解決的問題 (Purpose & Problems Solved)

處理含有負權邊的單源最短路徑查詢與負權環偵測.

## 時間與空間複雜度 (Complexity)

時間 O(V * E), 空間 O(V).

## 實作參照 (Code Reference)

- [pkg/algo/graph/bellman_ford.go](../../../../pkg/algo/graph/bellman_ford.go)

## 相關題目 (Questions)

- 尚無對應題目
