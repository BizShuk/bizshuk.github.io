# LongestCommonSubsequence (最長公共子序列)

## 實作方式 (Implementation)

建立二維 DP 表 `dp[i][j]` 比較兩序列字元是否相等並轉移狀態.

## 作用與解決的問題 (Purpose & Problems Solved)

計算兩個字串或序列的最長公共子序列長度, 用於文本比對 (diff) 與相似度計算.

## 時間與空間複雜度 (Complexity)

時間 O(M *N), 空間 O(M* N) (可優化至 O(min(M, N))).

## 實作參照 (Code Reference)

- [pkg/algo/dp/lcs.go](../../../../pkg/algo/dp/lcs.go)

## 相關題目 (Questions)

- [medium/visa/longest_common_subsequence/index.html](../../../../medium/visa/longest_common_subsequence/index.html)
