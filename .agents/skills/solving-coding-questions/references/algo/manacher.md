# Manacher (最長回文子串)

## 實作方式 (Implementation)

插入分隔符統一奇偶長度, 利用回文對稱性與半徑陣列線性擴展.

## 作用與解決的問題 (Purpose & Problems Solved)

在線性時間內找出字串中最長回文子串.

## 時間與空間複雜度 (Complexity)

時間 O(N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/algo/stringalgo/manacher.go](../../../../pkg/algo/stringalgo/manacher.go)

## 相關題目 (Questions)

- [medium/visa/longest_palindromic_substring/index.html](../../../../medium/visa/longest_palindromic_substring/index.html)
