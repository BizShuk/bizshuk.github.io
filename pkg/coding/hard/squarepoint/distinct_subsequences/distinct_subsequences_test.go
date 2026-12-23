package main

import "testing"

func TestNumDistinct(t *testing.T) {
	tests := []struct {
		name string
		s    string
		tgt  string
		want int
	}{
		{name: "leetcode example 1", s: "rabbbit", tgt: "rabbit", want: 3},
		{name: "leetcode example 2", s: "babgbag", tgt: "bag", want: 5},
		{name: "out-of-order early b ignored", s: "rbabbbit", tgt: "rabbit", want: 3},
		{name: "short trace rbabbrabb rab", s: "rbabbrabb", tgt: "rab", want: 8},
		{name: "empty target", s: "abc", tgt: "", want: 1},
		{name: "s shorter than t", s: "ab", tgt: "abc", want: 0},
		{name: "no match", s: "aaaa", tgt: "b", want: 0},
	}

	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			if got := NumDistinct2D(tc.s, tc.tgt); got != tc.want {
				t.Fatalf("NumDistinct2D(%q, %q) = %d, want %d", tc.s, tc.tgt, got, tc.want)
			}
			if got := NumDistinct1D(tc.s, tc.tgt); got != tc.want {
				t.Fatalf("NumDistinct1D(%q, %q) = %d, want %d", tc.s, tc.tgt, got, tc.want)
			}
		})
	}
}
