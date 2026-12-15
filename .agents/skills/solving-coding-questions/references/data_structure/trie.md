# Trie (字典樹)

## 實作方式 (Implementation)

以樹狀節點儲存字元分支 (`children` map 或固定陣列) 與結尾標記 `isEnd` / 計數.

## 作用與解決的問題 (Purpose & Problems Solved)

高效進行字串前綴匹配、自動補全與字典詞頻統計.

## 時間與空間複雜度 (Complexity)

插入與查詢 O(L) (L 為字串長度), 空間 O(總字元數).

## 實作參照 (Code Reference)

- [pkg/data_structure/trie.go](../../../../pkg/data_structure/trie.go)

## 相關題目 (Questions)

- [medium/hackerrank/contacts/index.html](../../../../medium/hackerrank/contacts/index.html)
- [medium/visa/longest_common_prefix_lookup/index.html](../../../../medium/visa/longest_common_prefix_lookup/index.html)
