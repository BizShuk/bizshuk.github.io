# DoublyLinkedList (雙向鏈結串列)

## 實作方式 (Implementation)

維護 `head` 與 `tail` 哨兵節點, 每個節點同時持有 `Prev` 與 `Next` 指標.

## 作用與解決的問題 (Purpose & Problems Solved)

支援頭尾及任意已知節點的 O(1) 插入與刪除, 常與 HashMap 搭配實作 LRU / LFU Cache.

## 時間與空間複雜度 (Complexity)

頭尾/指定節點插入與刪除 O(1), 搜尋 O(N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/doubly_linked_list.go](../../../../pkg/data_structure/doubly_linked_list.go)

## 相關題目 (Questions)

- [hard/leetcode/lru_cache/index.html](../../../../hard/leetcode/lru_cache/index.html)
