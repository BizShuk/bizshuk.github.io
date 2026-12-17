# DifferenceArray (差分陣列)

## 實作方式 (Implementation)

記錄相鄰元素的差值 `diff[i] = a[i] - a[i-1]`, 區間 `[L, R]` 加減只需修改兩端點.

## 作用與解決的問題 (Purpose & Problems Solved)

高效處理大量離線區間增減操作, 最後透過前綴和還原陣列.

## 時間與空間複雜度 (Complexity)

單次區間修改 O(1), 還原 O(N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/algo/prefix/difference_array.go](../../../../pkg/algo/prefix/difference_array.go)

## 相關題目 (Questions)

- [hard/hackerrank/array_manipulation/index.html](../../../../hard/hackerrank/array_manipulation/index.html)
