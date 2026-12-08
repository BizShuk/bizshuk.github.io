# AhoCorasick (AC 自動機)

## 實作方式 (Implementation)

在 Trie 樹上結合類似 KMP 的失配指標 (Failure Link), 構成多模式有限狀態機.

## 作用與解決的問題 (Purpose & Problems Solved)

一次掃描文本同時匹配多個關鍵字模式串.

## 時間與空間複雜度 (Complexity)

建樹 O(總模式長), 匹配 O(N + 匹配數), 空間 O(總模式長).

## 實作參照 (Code Reference)

- [pkg/algo/stringalgo/aho_corasick.go](../../../../pkg/algo/stringalgo/aho_corasick.go)

## 相關題目 (Questions)

- 尚無對應題目
