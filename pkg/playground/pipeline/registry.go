package pipeline

import (
	"context"
	"errors"
	"fmt"

	"github.com/synoptiq/go-fluxus"
)

// Step 是可任意排序的步驟; 輸入與輸出同型別, 才能自由調換順序
type Step = fluxus.Stage[string, string]

var registry = map[string]Step{}

// Register 以名稱註冊步驟, 重複註冊視為程式錯誤
func Register(name string, fn func(context.Context, string) (string, error)) {
	if _, exists := registry[name]; exists {
		panic(fmt.Sprintf("pipeline: step %q already registered", name))
	}
	registry[name] = fluxus.StageFunc[string, string](fn)
}

// Build 依名稱順序把已註冊的步驟串成一條 pipeline
func Build(names []string) (Step, error) {
	if len(names) == 0 {
		return nil, errors.New("no steps")
	}

	var chain Step
	for _, name := range names {
		step, ok := registry[name]
		if !ok {
			return nil, fmt.Errorf("unknown step %q", name)
		}
		if chain == nil {
			chain = step
			continue
		}
		chain = fluxus.Chain(chain, step)
	}
	return chain, nil
}
