# TreeLCA (最近公共祖先)

## 實作方式 (Implementation)

透過倍增法 (Binary Lifting) 預處理每個節點的 2^k 級祖先與深度.

## 作用與解決的問題 (Purpose & Problems Solved)

快速查詢樹上任意兩節點的最近公共祖先 (LCA) 與兩點間距離.

## 時間與空間複雜度 (Complexity)

預處理 O(N log N), 單次查詢 O(log N), 空間 O(N log N).

## 實作參照 (Code Reference)

- [pkg/data_structure/tree_lca.go](../../../../pkg/data_structure/tree_lca.go)

## 相關題目 (Questions)

- [hard/hackerrank/lowest_common_ancestor/index.html](../../../../hard/hackerrank/lowest_common_ancestor/index.html)
- [medium/meta/lowest_common_ancestor_binary_tree/index.html](../../../../medium/meta/lowest_common_ancestor_binary_tree/index.html)
