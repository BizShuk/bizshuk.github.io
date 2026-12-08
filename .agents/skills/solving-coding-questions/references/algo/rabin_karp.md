# RabinKarpSearcher (Rabin-Karp 滾動雜湊)

## 實作方式 (Implementation)

使用滾動雜湊 (Rolling Hash) 在 O(1) 時間內更新滑動視窗的字串雜湊值.

## 作用與解決的問題 (Purpose & Problems Solved)

進行單模式或多模式字串比對與重複子串偵測.

## 時間與空間複雜度 (Complexity)

平均時間 O(N + M), 最壞 O(N * M), 空間 O(1).

## 實作參照 (Code Reference)

- [pkg/algo/stringalgo/rabin_karp.go](../../../../pkg/algo/stringalgo/rabin_karp.go)

## 相關題目 (Questions)

- 尚無對應題目
