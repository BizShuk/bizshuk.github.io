package main

import (
	"flag"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type exampleItem struct {
	name string
	fn   func()
}

func main() {
	var exampleName string
	flag.StringVar(&exampleName, "example", "all", "specific example to run (default: all)")
	flag.StringVar(&exampleName, "run", "all", "alias for -example")
	flag.Parse()

	examples := []exampleItem{
		{"bipartite_matching", Example_bipartiteMatching},
		{"max_flow", Example_maxFlow},
	}

	runItem := func(item exampleItem) {
		if len(examples) > 1 {
			fmt.Printf("--- %s ---\n", item.name)
		}
		item.fn()
	}

	if exampleName == "all" || exampleName == "" {
		for _, item := range examples {
			runItem(item)
		}
		return
	}

	for i, item := range examples {
		if strings.EqualFold(item.name, exampleName) || exampleName == strconv.Itoa(i+1) || (item.name == "bipartite_matching" && strings.EqualFold(exampleName, "bipartite")) {
			runItem(item)
			return
		}
	}

	fmt.Fprintf(os.Stderr, "unknown example %q. Available: all", exampleName)
	for _, item := range examples {
		fmt.Fprintf(os.Stderr, ", %s", item.name)
	}
	fmt.Fprintln(os.Stderr)
	os.Exit(1)
}
