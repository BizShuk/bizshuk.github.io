package main

// TwoSum [Single-Pass Complement Scan] returns [prevIndex, currIndex] with nums[prevIndex]+nums[currIndex] == target for the earliest
// completing pair (smallest currIndex, then smallest prevIndex), or an empty slice if none.
func TwoSum(nums []int, target int) []int {
	seen := NewComplementIndex(len(nums))
	for currIndex, value := range nums {
		// [Complement Lookup]
		if prevIndex, exists := seen.Find(target - value); exists {
			return []int{prevIndex, currIndex}
		}
		// [First-Index Recording]
		seen.Record(value, currIndex)
	}
	return []int{}
}
