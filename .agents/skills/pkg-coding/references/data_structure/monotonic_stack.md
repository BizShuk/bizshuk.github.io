# MonotonicStack (單調棧)

## 實作方式 (Implementation)

維護棧內元素嚴格遞增或遞減, 新元素進入前先彈出破壞單調性的元素.

## 作用與解決的問題 (Purpose & Problems Solved)

在 O(N) 時間內找出每個元素左/右側第一個更大或更小的元素 (如接雨水、柱狀圖最大矩形).

## 時間與空間複雜度 (Complexity)

每個元素最多進出棧一次, 時間 O(N), 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/monotonic_stack.go](../../../../pkg/data_structure/monotonic_stack.go)

## 相關題目 (Questions)

- [medium/leetcode/asteroid_collision/index.html](../../../../medium/leetcode/asteroid_collision/index.html)
- [hard/leetcode/trapping_rain_water/index.html](../../../../hard/leetcode/trapping_rain_water/index.html)
