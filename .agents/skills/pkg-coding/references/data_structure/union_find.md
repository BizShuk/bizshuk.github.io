# UnionFind (並查集)

## 實作方式 (Implementation)

以 `parent` 與 `rank`/`size` 陣列實作, 結合路徑壓縮 (Path Compression) 與按秩合併.

## 作用與解決的問題 (Purpose & Problems Solved)

高效維護動態連通性, 支援合併兩個集合與查詢兩元素是否屬於同一集合 (如 Kruskal MST、連通分量數).

## 時間與空間複雜度 (Complexity)

Find / Union 均攤 O(alpha(N)) 近似常數, 空間 O(N).

## 實作參照 (Code Reference)

- [pkg/data_structure/union_find.go](../../../../pkg/data_structure/union_find.go)

## 相關題目 (Questions)

- [medium/hackerrank/roads_and_libraries/index.html](../../../../medium/hackerrank/roads_and_libraries/index.html)
- [hard/google/gcd_sort_of_an_array/index.html](../../../../hard/google/gcd_sort_of_an_array/index.html)
