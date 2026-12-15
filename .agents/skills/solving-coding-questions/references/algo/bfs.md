# BreadthFirstSearch (廣度優先搜尋)

## 實作方式 (Implementation)

使用 FIFO 佇列與 `visited` 陣列由起點逐層向外擴展走訪.

## 作用與解決的問題 (Purpose & Problems Solved)

計算無權圖的最短路徑、連通分量與層序遍歷.

## 時間與空間複雜度 (Complexity)

時間 O(V + E), 空間 O(V).

## 實作參照 (Code Reference)

- [pkg/algo/graph/bfs.go](../../../../pkg/algo/graph/bfs.go)

## 相關題目 (Questions)

- [medium/hackerrank/shortest_reach/index.html](../../../../medium/hackerrank/shortest_reach/index.html)
- [hard/google/shortest_path_with_obstacles_elimination/index.html](../../../../hard/google/shortest_path_with_obstacles_elimination/index.html)
