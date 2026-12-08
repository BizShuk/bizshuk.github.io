# Kruskal (最小生成樹)

## 實作方式 (Implementation)

將所有邊依權重由小到大排序, 搭配 UnionFind 依序加入不形成環的最小邊.

## 作用與解決的問題 (Purpose & Problems Solved)

在連通無向加權圖中找出總權重最小的生成樹 (MST), 適合稀疏圖.

## 時間與空間複雜度 (Complexity)

時間 O(E log E), 空間 O(V + E).

## 實作參照 (Code Reference)

- [pkg/algo/graph/kruskal.go](../../../../pkg/algo/graph/kruskal.go)

## 相關題目 (Questions)

- 尚無對應題目
