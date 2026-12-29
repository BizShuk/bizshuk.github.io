package pipeline

import (
	"context"
	"strconv"
	"unicode/utf8"

	"github.com/synoptiq/go-fluxus"
)

// ExampleWordLengths 任務 4: Map 以固定並行數處理每個元素, 輸出維持輸入順序
func ExampleWordLengths() {
	length := fluxus.StageFunc[string, int](func(_ context.Context, word string) (int, error) {
		return utf8.RuneCountInString(word), nil
	})

	lengths, err := fluxus.NewMap[string, int](length).
		WithConcurrency(2).
		Process(context.Background(), []string{"go", "fluxus", "衝浪"})
	report("4. Map / word lengths", lengths, err)
}

// ExampleParseNumbers 任務 5: Map 收集全部錯誤, 失敗的元素為 zero value, 其餘結果保留
func ExampleParseNumbers() {
	parse := fluxus.StageFunc[string, int](func(_ context.Context, s string) (int, error) {
		return strconv.Atoi(s)
	})

	numbers, err := fluxus.NewMap[string, int](parse).
		WithCollectErrors(true).
		Process(context.Background(), []string{"10", "oops", "30"})
	report("5. Map + CollectErrors / parse numbers", numbers, err)
}

// ExampleBatchSums 任務 6: Buffer 每 3 筆切成一批, 每批輸出一個總和
func ExampleBatchSums() {
	sums, err := fluxus.NewBuffer(3, func(_ context.Context, batch []int) ([]int, error) {
		sum := 0
		for _, n := range batch {
			sum += n
		}
		return []int{sum}, nil
	}).Process(context.Background(), []int{1, 2, 3, 4, 5, 6, 7})
	report("6. Buffer / batch sums", sums, err)
}
