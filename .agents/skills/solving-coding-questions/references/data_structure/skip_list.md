# SkipList (跳表)

## 實作方式 (Implementation)

在有序鏈結串列上建立多層隨機索引指標, 透過拋硬幣決定節點層數.

## 作用與解決的問題 (Purpose & Problems Solved)

提供與平衡樹相當的有序集合搜尋、插入與刪除效能, 實作較紅黑樹簡單 (如 Redis ZSet).

## 時間與空間複雜度 (Complexity)

期望查詢/插入/刪除 O(log N), 最壞 O(N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/skip_list.go](../../../../pkg/data_structure/skip_list.go)

## 相關題目 (Questions)

- 尚無對應題目
