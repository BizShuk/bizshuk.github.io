# Dijkstra (單源最短路徑)

## 實作方式 (Implementation)

貪心結合 MinHeap / PriorityQueue, 每次取出距離起點最近的未確定節點進行鬆弛 (Relaxation).

## 作用與解決的問題 (Purpose & Problems Solved)

計算非負權重圖中單一起點到所有節點的最短路徑.

## 時間與空間複雜度 (Complexity)

時間 O((V + E) log V), 空間 O(V + E).

## 實作參照 (Code Reference)

- [pkg/algo/graph/dijkstra.go](../../../../pkg/algo/graph/dijkstra.go)

## 相關題目 (Questions)

- 尚無對應題目
