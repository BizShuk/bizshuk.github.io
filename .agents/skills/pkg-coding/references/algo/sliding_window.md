# SlidingWindow (滑動視窗)

## 實作方式 (Implementation)

維護左右指標 `[left, right]` 構成的連續子區間, 隨條件動態擴張與收縮.

## 作用與解決的問題 (Purpose & Problems Solved)

解決連續子陣列/子字串的最長、最短或目標和計數問題.

## 時間與空間複雜度 (Complexity)

時間 O(N), 空間 O(1) 或 O(字元集大小).

## 實作參照 (Code Reference)

- [pkg/algo/twopointers/sliding_window.go](../../../../pkg/algo/twopointers/sliding_window.go)

## 相關題目 (Questions)

- [hard/visa/sum_of_consecutive_numbers/index.html](../../../../hard/visa/sum_of_consecutive_numbers/index.html)
- [medium/amazon/max_server_redundancy/index.html](../../../../medium/amazon/max_server_redundancy/index.html)
