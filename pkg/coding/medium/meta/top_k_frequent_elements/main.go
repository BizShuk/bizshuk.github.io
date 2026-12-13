package main

import "fmt"

func main() {
	selector := NewFrequencyBucketSelector()

	fmt.Printf("TopKFrequent([1,1,1,2,2,3], 2) = %v\n",
		selector.TopKFrequent([]int{1, 1, 1, 2, 2, 3}, 2))
	fmt.Printf("TopKFrequent([1], 1) = %v\n",
		selector.TopKFrequent([]int{1}, 1))
	fmt.Printf("TopKFrequent([1,2,1,2,1,2,3,1,3,2], 2) = %v\n",
		selector.TopKFrequent([]int{1, 2, 1, 2, 1, 2, 3, 1, 3, 2}, 2))
}
