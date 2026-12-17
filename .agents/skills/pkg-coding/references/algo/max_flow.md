# MaxFlow (最大流)

## 實作方式 (Implementation)

使用 Dinic (分層圖 BFS + 多路增廣 DFS) 或 Edmonds-Karp 尋找增廣路徑更新殘餘網路.

## 作用與解決的問題 (Purpose & Problems Solved)

計算網路從源點到匯點的最大流量, 以及二分圖最大匹配與最小割.

## 時間與空間複雜度 (Complexity)

Edmonds-Karp O(V *E^2); Dinic 一般圖 O(V^2* E), 空間 O(V + E).

## 實作參照 (Code Reference)

- [pkg/algo/graph/max_flow.go](../../../../pkg/algo/graph/max_flow.go)

## 相關題目 (Questions)

- [hard/hackerrank/max_flow/index.html](../../../../hard/hackerrank/max_flow/index.html)
