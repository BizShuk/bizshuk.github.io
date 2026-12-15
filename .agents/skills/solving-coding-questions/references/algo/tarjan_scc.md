# TarjanSCC (強連通分量)

## 實作方式 (Implementation)

透過一次 DFS 維護 `dfn` (訪問序) 與 `low` (可追溯最早祖先) 並搭配棧切分分量.

## 作用與解決的問題 (Purpose & Problems Solved)

找出有向圖中所有強連通分量 (SCC), 常用於縮點轉為 DAG.

## 時間與空間複雜度 (Complexity)

時間 O(V + E), 空間 O(V).

## 實作參照 (Code Reference)

- [pkg/algo/graph/tarjan_scc.go](../../../../pkg/algo/graph/tarjan_scc.go)

## 相關題目 (Questions)

- [hard/general/strongly_connected_components/index.html](../../../../hard/general/strongly_connected_components/index.html)
