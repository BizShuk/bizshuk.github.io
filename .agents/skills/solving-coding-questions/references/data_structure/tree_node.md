# TreeNode (二元樹節點)

## 實作方式 (Implementation)

以 struct 儲存 `Val` 及左右子節點指標 `Left`、`Right`.

## 作用與解決的問題 (Purpose & Problems Solved)

表達階層式樹狀結構, 支援前/中/後序走訪、層序走訪、BST 搜尋與樹高計算.

## 時間與空間複雜度 (Complexity)

走訪與搜尋 O(N) (平衡 BST 搜尋 O(log N)), 空間 O(H) 遞迴深度.

## 實作參照 (Code Reference)

- [pkg/data_structure/tree_node.go](../../../../pkg/data_structure/tree_node.go)

## 相關題目 (Questions)

- [easy/leetcode/maximum_depth_of_binary_tree/index.html](../../../../easy/leetcode/maximum_depth_of_binary_tree/index.html)
