# Bitmask DP (狀態壓縮動態規劃)

## 實作方式 (Implementation)

將集合元素的選取狀態壓縮成整數二進位位元, 作為 DP 狀態維度.

## 作用與解決的問題 (Purpose & Problems Solved)

解決小規模集合 (N <= 20) 的旅行推銷員 (TSP)、任務指派與覆蓋問題.

## 時間與空間複雜度 (Complexity)

時間 O(2^N *N^2) 或 O(2^N* N), 空間 O(2^N * N).

## 實作參照 (Code Reference)

- 尚未抽成 `pkg/` 共用套件

## 相關題目 (Questions)

- [hard/hackerrank/bitmask_dp/index.html](../../../../hard/hackerrank/bitmask_dp/index.html)
