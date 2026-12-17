# FloydWarshall (全源最短路徑)

## 實作方式 (Implementation)

透過三層迴圈 DP 以每個節點 `k` 作為中繼點更新任兩點間最短距離 `dist[i][j]`.

## 作用與解決的問題 (Purpose & Problems Solved)

一次計算圖中所有點對之間的最短路徑 (All-Pairs Shortest Path).

## 時間與空間複雜度 (Complexity)

時間 O(V^3), 空間 O(V^2).

## 實作參照 (Code Reference)

- [pkg/algo/graph/floyd_warshall.go](../../../../pkg/algo/graph/floyd_warshall.go)

## 相關題目 (Questions)

- 尚無對應題目
