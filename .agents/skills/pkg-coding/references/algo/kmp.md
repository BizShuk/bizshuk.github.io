# KMPSearcher (KMP 字串搜尋)

## 實作方式 (Implementation)

預處理模式串的 LPS (最長相等前後綴) 陣列, 失配時跳轉而不回退主串指標.

## 作用與解決的問題 (Purpose & Problems Solved)

在線性時間內完成單模式字串匹配.

## 時間與空間複雜度 (Complexity)

時間 O(N + M), 空間 O(M) (M 為模式串長度).

## 實作參照 (Code Reference)

- [pkg/algo/stringalgo/kmp.go](../../../../pkg/algo/stringalgo/kmp.go)

## 相關題目 (Questions)

- 尚無對應題目
