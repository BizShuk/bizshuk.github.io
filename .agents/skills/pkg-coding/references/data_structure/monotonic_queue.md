# MonotonicQueue (單調佇列)

## 實作方式 (Implementation)

以雙端佇列 (Deque) 維護視窗內元素的單調性, 隊首永遠是目前視窗最值.

## 作用與解決的問題 (Purpose & Problems Solved)

解決固定或可變長度的滑動視窗最值問題 (Sliding Window Maximum/Minimum).

## 時間與空間複雜度 (Complexity)

每個元素最多進出佇列一次, 時間 O(N), 空間 O(K) (視窗大小).

## 實作參照 (Code Reference)

- [pkg/data_structure/monotonic_queue.go](../../../../pkg/data_structure/monotonic_queue.go)

## 相關題目 (Questions)

- 尚無對應題目
