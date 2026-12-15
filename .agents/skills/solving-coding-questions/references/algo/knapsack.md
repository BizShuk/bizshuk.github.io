# KnapsackSolver (背包問題)

## 實作方式 (Implementation)

使用二維或滾動一維 DP 陣列記錄在容量限制下的最佳價值或組合數.

## 作用與解決的問題 (Purpose & Problems Solved)

解決 0/1 背包、完全背包與硬幣找零等資源分配最佳化問題.

## 時間與空間複雜度 (Complexity)

時間 O(N * W) (N 為物品數, W 為容量), 空間 O(W).

## 實作參照 (Code Reference)

- [pkg/algo/dp/knapsack.go](../../../../pkg/algo/dp/knapsack.go)

## 相關題目 (Questions)

- [medium/hackerrank/coin_change/index.html](../../../../medium/hackerrank/coin_change/index.html)
