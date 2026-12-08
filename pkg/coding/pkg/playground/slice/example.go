package slice

import (
	"cmp"
	"fmt"
	"slices"
	"sort"
)

// sampleSlice 提供包含遞增、遞減與重複元素的代表性固定切片複本
func sampleSlice() []int {
	return []int{42, 10, 88, 10, 5, 23, 88, 1, 99, 5}
}

// ExampleSortAscending 展示遞增排序（含重複值）
func ExampleSortAscending() {
	s := sampleSlice()
	fmt.Printf("Before Ascending Sort: %v\n", s)

	sort.Slice(s, func(i, j int) bool {
		return s[i] < s[j]
	})
	fmt.Printf("After Ascending Sort:  %v\n", s)
}

// ExampleSortDescending 展示遞減排序（含重複值）
func ExampleSortDescending() {
	s := sampleSlice()
	fmt.Printf("Before Descending Sort: %v\n", s)

	sort.Slice(s, func(i, j int) bool {
		return s[i] > s[j]
	})
	fmt.Printf("After Descending Sort:  %v\n", s)
}

// ExampleSlicesSort 展示使用標準函式庫 slices 套件進行遞增與自訂比較排序
func ExampleSlicesSort() {
	sAsc := sampleSlice()
	slices.Sort(sAsc)
	fmt.Printf("slices.Sort (Ascending):  %v\n", sAsc)

	sDesc := sampleSlice()
	slices.SortFunc(sDesc, func(a, b int) int {
		return cmp.Compare(b, a)
	})
	fmt.Printf("slices.SortFunc (Descending): %v\n", sDesc)
}
