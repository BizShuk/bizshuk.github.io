package main

import "sort"

// TopKNotionalSort [Streaming Parse + Group-By + Full Sort] returns the top k
// symbols ranked by total notional descending, then symbol ascending.
//
// Time: O(N + G log G), Space: O(N + G), where N is input size and G is distinct symbols.
func TopKNotionalSort(rawCSV string, k int) []SymbolNotional {
	return selectTopK(rawCSV, k, func(symbols map[string]SymbolNotional, k int) []SymbolNotional {
		items := make([]SymbolNotional, 0, len(symbols))
		for _, item := range symbols {
			items = append(items, item)
		}

		sort.Slice(items, func(i, j int) bool {
			return betterThan(items[i], items[j])
		})

		if k < len(items) {
			return items[:k]
		}
		return items
	})
}

func selectTopK(rawCSV string, k int, rank func(map[string]SymbolNotional, int) []SymbolNotional) []SymbolNotional {
	if k <= 0 {
		return []SymbolNotional{}
	}

	symbols := NewModelFile(rawCSV).Symbols
	if len(symbols) == 0 {
		return []SymbolNotional{}
	}
	return rank(symbols, k)
}
