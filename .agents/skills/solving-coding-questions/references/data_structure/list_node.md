# ListNode (單向鏈結串列節點)

## 實作方式 (Implementation)

以 struct 儲存 `Val` 與指向下一個節點的指標 `Next`.

## 作用與解決的問題 (Purpose & Problems Solved)

建構單向鏈結串列, 支援 O(1) 節點插入與刪除, 用於反轉串列、快慢指標與合併有序串列.

## 時間與空間複雜度 (Complexity)

存取 O(N), 插入/刪除 (已知前驅) O(1), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/list_node.go](../../../../pkg/data_structure/list_node.go)

## 相關題目 (Questions)

- 尚無對應題目
