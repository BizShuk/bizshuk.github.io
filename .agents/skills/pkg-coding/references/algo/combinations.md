# CombinationGenerator (組合生成)

## 實作方式 (Implementation)

透過遞迴與起點索引 `startIndex` 控制選取順序, 避免重複選取.

## 作用與解決的問題 (Purpose & Problems Solved)

列舉從 N 個元素中選出 K 個的所有無序組合.

## 時間與空間複雜度 (Complexity)

時間 O(C(N, K) * K), 空間 O(K) 遞迴深度.

## 實作參照 (Code Reference)

- [pkg/algo/backtrack/combinations.go](../../../../pkg/algo/backtrack/combinations.go)

## 相關題目 (Questions)

- 尚無對應題目
