package main

import ds "coding/pkg/data_structure/heap"

// MedianFinder maintains a balanced dual-heap over a streaming sequence.
type MedianFinder struct {
	lowerHalf *ds.MaxHeap[int]
	upperHalf *ds.MinHeap[int]
}

// NewMedianFinder initializes an empty MedianFinder.
func NewMedianFinder() *MedianFinder {
	return &MedianFinder{
		lowerHalf: ds.NewMaxHeap[int](),
		upperHalf: ds.NewMinHeap[int](),
	}
}

// AddNum inserts a new integer into the balanced heaps.
func (finder *MedianFinder) AddNum(value int) {
	finder.lowerHalf.Push(value)
	finder.upperHalf.Push(finder.lowerHalf.Pop())
	if finder.upperHalf.Len() > finder.lowerHalf.Len() {
		finder.lowerHalf.Push(finder.upperHalf.Pop())
	}
}

// FindMedian returns the median of all inserted integers.
func (finder *MedianFinder) FindMedian() float64 {
	lowerTop, _ := finder.lowerHalf.Peek()
	if finder.lowerHalf.Len() > finder.upperHalf.Len() {
		return float64(lowerTop)
	}
	upperTop, _ := finder.upperHalf.Peek()
	return float64(lowerTop+upperTop) / 2.0
}
