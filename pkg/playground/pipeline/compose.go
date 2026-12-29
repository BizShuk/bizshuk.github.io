package pipeline

import (
	"context"
	"fmt"
	"strings"

	"github.com/synoptiq/go-fluxus"
)

// report 統一輸出單一任務的結果或錯誤
func report(task string, result any, err error) {
	if err != nil {
		fmt.Printf("%s: result=%v error=%v\n", task, result, err)
		return
	}
	fmt.Printf("%s: %v\n", task, result)
}

// ExampleSlug 任務 1: Chain 串接兩個不同型別的 stage, 把標題轉成 slug
func ExampleSlug() {
	split := fluxus.StageFunc[string, []string](func(_ context.Context, title string) ([]string, error) {
		return strings.Fields(strings.ToLower(title)), nil
	})
	join := fluxus.StageFunc[[]string, string](func(_ context.Context, words []string) (string, error) {
		return strings.Join(words, "-"), nil
	})

	p := fluxus.NewPipeline(fluxus.Chain(split, join))
	slug, err := p.Process(context.Background(), "  Go Fluxus   Pipeline ")
	report("1. Chain / slug", slug, err)
}

// ExampleTextVariants 任務 2: FanOut 把同一份輸入同時送給多個 stage, 結果依 stage 順序排列
func ExampleTextVariants() {
	upper := fluxus.StageFunc[string, string](func(_ context.Context, s string) (string, error) {
		return strings.ToUpper(s), nil
	})
	repeat := fluxus.StageFunc[string, string](func(_ context.Context, s string) (string, error) {
		return strings.Repeat(s, 2), nil
	})

	variants, err := fluxus.NewFanOut[string, string](upper, repeat).Process(context.Background(), "surf")
	report("2. FanOut / text variants", variants, err)
}

// ExampleOrderTotal 任務 3: Parallel = FanOut + FanIn, 並行算出小計, 稅與運費後加總
func ExampleOrderTotal() {
	subtotal := fluxus.StageFunc[int, int](func(_ context.Context, price int) (int, error) {
		return price, nil
	})
	tax := fluxus.StageFunc[int, int](func(_ context.Context, price int) (int, error) {
		return price * 5 / 100, nil
	})
	shipping := fluxus.StageFunc[int, int](func(_ context.Context, price int) (int, error) {
		if price >= 1000 {
			return 0, nil
		}
		return 60, nil
	})
	sum := func(parts []int) (int, error) {
		total := 0
		for _, part := range parts {
			total += part
		}
		return total, nil
	}

	total, err := fluxus.Parallel([]fluxus.Stage[int, int]{subtotal, tax, shipping}, sum).
		Process(context.Background(), 800)
	report("3. Parallel / order total", total, err)
}
