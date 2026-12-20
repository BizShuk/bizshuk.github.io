package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration demonstrates Kadane's Algorithm and boundary tracking on Maximum Subarray.
func Example_integration() {
	nums1 := []int{-2, 1, -3, 4, -1, 2, 1, -5, 4}
	sum1, l1, r1 := MaxSubArrayWithBounds(nums1)
	fmt.Printf("nums1: sum=%d, range=[%d..%d], subarray=%v\n", sum1, l1, r1, nums1[l1:r1+1])
	fmt.Println("nums2:", MaxSubArray([]int{1}))
	fmt.Println("nums3:", MaxSubArray([]int{5, 4, -1, 7, 8}))

	// Output:
	// nums1: sum=6, range=[3..6], subarray=[4 -1 2 1]
	// nums2: 1
	// nums3: 23
}
