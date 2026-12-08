# Prim (最小生成樹)

## 實作方式 (Implementation)

從單一節點出發, 使用 MinHeap 每次挑選連接已選集合與未選集合的最小權重邊.

## 作用與解決的問題 (Purpose & Problems Solved)

建構無向加權圖的最小生成樹 (MST), 適合稠密圖.

## 時間與空間複雜度 (Complexity)

時間 O((V + E) log V), 空間 O(V + E).

## 實作參照 (Code Reference)

- [pkg/algo/graph/prim.go](../../../../pkg/algo/graph/prim.go)

## 相關題目 (Questions)

- 尚無對應題目
