# KahnTopologicalSort (拓撲排序)

## 實作方式 (Implementation)

計算每個節點的入度 (In-degree), 將入度為 0 的節點放入佇列並逐一移除其出邊.

## 作用與解決的問題 (Purpose & Problems Solved)

對有向無環圖 (DAG) 進行依賴排序 (如專案排程、課程先修), 並可偵測循環依賴.

## 時間與空間複雜度 (Complexity)

時間 O(V + E), 空間 O(V).

## 實作參照 (Code Reference)

- [pkg/algo/graph/kahn_topological_sort.go](../../../../pkg/algo/graph/kahn_topological_sort.go)

## 相關題目 (Questions)

- [medium/google/delayed_projects/index.html](../../../../medium/google/delayed_projects/index.html)
