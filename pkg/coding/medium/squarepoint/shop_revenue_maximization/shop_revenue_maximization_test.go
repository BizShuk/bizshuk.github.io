package main

import "testing"

func TestMaxRevenue(t *testing.T) {
	tests := []struct {
		name     string
		quantity []int
		m        int64
		want     int64
	}{
		{name: "exact cut m=4", quantity: []int{2, 3, 5}, m: 4, want: 15},
		{name: "partial T layer m=5", quantity: []int{2, 3, 5}, m: 5, want: 17},
		{name: "example [1,2,4] m=4", quantity: []int{1, 2, 4}, m: 4, want: 11},
		{name: "sell entire inventory", quantity: []int{2, 3, 5}, m: 10, want: 24},
		{name: "single item partial", quantity: []int{5}, m: 3, want: 12},
		{name: "zero customers", quantity: []int{2, 3, 5}, m: 0, want: 0},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			if got := MaxRevenueBinarySearch(tc.quantity, tc.m); got != tc.want {
				t.Fatalf("MaxRevenueBinarySearch(%v, %d) = %d, want %d", tc.quantity, tc.m, got, tc.want)
			}
			if got := MaxRevenueHeap(tc.quantity, tc.m); got != tc.want {
				t.Fatalf("MaxRevenueHeap(%v, %d) = %d, want %d", tc.quantity, tc.m, got, tc.want)
			}
		})
	}
}
