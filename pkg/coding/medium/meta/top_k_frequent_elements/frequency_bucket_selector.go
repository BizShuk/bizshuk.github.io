package main

// FrequencyBucketSelector [Bucket Sort] selects the top frequent elements in O(N) time.
type FrequencyBucketSelector struct{}

// NewFrequencyBucketSelector creates a selector backed by frequency buckets.
func NewFrequencyBucketSelector() *FrequencyBucketSelector {
	return &FrequencyBucketSelector{}
}

// TopKFrequent [Frequency Counting & Bucket Selection] returns the targetCount most frequent elements.
func (s *FrequencyBucketSelector) TopKFrequent(nums []int, targetCount int) []int {
	// [Frequency Counting] Tally occurrences of each distinct value.
	freqMap := make(map[int]int, len(nums))
	for _, val := range nums {
		freqMap[val]++
	}

	// [Bucket Grouping] Group values into buckets indexed by their exact frequency.
	buckets := make([][]int, len(nums)+1)
	for val, freq := range freqMap {
		buckets[freq] = append(buckets[freq], val)
	}

	// [Reverse Bucket Scan] Collect from highest frequency down until targetCount elements are gathered.
	result := make([]int, 0, targetCount)
	for freq := len(nums); freq >= 1 && len(result) < targetCount; freq-- {
		for _, val := range buckets[freq] {
			result = append(result, val)
			if len(result) == targetCount {
				break
			}
		}
	}
	return result
}

// TopKFrequent exposes the top-level judge signature.
func TopKFrequent(nums []int, targetCount int) []int {
	return NewFrequencyBucketSelector().TopKFrequent(nums, targetCount)
}
