package pipeline

import (
	"context"
	_ "embed"
	"fmt"
	"strings"

	"gopkg.in/yaml.v3"
)

//go:embed flows.yaml
var flowsYAML []byte

type flowConfig struct {
	Flows []struct {
		Name  string   `yaml:"name"`
		Steps []string `yaml:"steps"`
	} `yaml:"flows"`
}

func init() {
	Register("trim", func(_ context.Context, s string) (string, error) {
		return strings.TrimSpace(s), nil
	})
	Register("lower", func(_ context.Context, s string) (string, error) {
		return strings.ToLower(s), nil
	})
	Register("dash", func(_ context.Context, s string) (string, error) {
		return strings.ReplaceAll(s, " ", "-"), nil
	})
	Register("exclaim", func(_ context.Context, s string) (string, error) {
		return s + "!", nil
	})
}

// ExampleYAMLFlows 任務 11: 步驟以名稱註冊, 執行順序由 flows.yaml 決定
func ExampleYAMLFlows() {
	var cfg flowConfig
	if err := yaml.Unmarshal(flowsYAML, &cfg); err != nil {
		report("11. Registry + YAML", nil, err)
		return
	}

	for _, flow := range cfg.Flows {
		task := fmt.Sprintf("11. Registry + YAML / %s %v", flow.Name, flow.Steps)
		chain, err := Build(flow.Steps)
		if err != nil {
			report(task, nil, err)
			continue
		}
		result, err := chain.Process(context.Background(), " Go Fluxus ")
		report(task, fmt.Sprintf("%q", result), err)
	}
}
