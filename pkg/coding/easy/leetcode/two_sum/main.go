package main

import "fmt"

func main() {
	Example_integration()
}

// Example_integration runs the whole one-pass scan: ComplementIndex answers
// "have I already seen target-x?" and TwoSum is the loop that keeps asking.
func Example_integration() {
	nums, target := []int{2, 7, 11, 15}, 9

	index := NewComplementIndex(len(nums))
	for currIndex, value := range nums {
		if prevIndex, exists := index.Find(target - value); exists {
			fmt.Printf("nums[%d]=%d completes nums[%d]=%d\n", currIndex, value, prevIndex, nums[prevIndex])
			break
		}
		index.Record(value, currIndex)
		fmt.Printf("nums[%d]=%d recorded, no partner yet\n", currIndex, value)
	}

	// Output:
	// nums[0]=2 recorded, no partner yet
	// nums[1]=7 completes nums[0]=2
}
