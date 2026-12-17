# BinaryTrie (二進位字典樹)

## 實作方式 (Implementation)

將整數依最高位到最低位 (0/1) 存入二元樹節點.

## 作用與解決的問題 (Purpose & Problems Solved)

在集合中快速尋找與給定數值 XOR 結果最大或最小的配對.

## 時間與空間複雜度 (Complexity)

插入與查詢 O(B) (B 為位元數, 如 32 或 64), 空間 O(N * B).

## 實作參照 (Code Reference)

- [pkg/data_structure/binary_trie.go](../../../../pkg/data_structure/binary_trie.go)

## 相關題目 (Questions)

- [hard/hackerrank/maximum_xor/index.html](../../../../hard/hackerrank/maximum_xor/index.html)
