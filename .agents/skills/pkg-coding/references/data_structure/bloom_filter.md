# BloomFilter (布隆過濾器)

## 實作方式 (Implementation)

使用一個長度為 m 的位元陣列與 k 個獨立雜湊函式映射元素位置.

## 作用與解決的問題 (Purpose & Problems Solved)

以極低記憶體判斷元素是否「可能存在」或「絕對不存在」, 常用於快取穿透防護與去重.

## 時間與空間複雜度 (Complexity)

插入與查詢 O(k) 常數時間, 空間 O(m) 位元.

## 實作參照 (Code Reference)

- [pkg/data_structure/bloom_filter.go](../../../../pkg/data_structure/bloom_filter.go)

## 相關題目 (Questions)

- 尚無對應題目
