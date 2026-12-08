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
		{"modulo", Example_modulo},
		{"inequality", Example_inequality},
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

	for index, item := range examples {
		if strings.EqualFold(item.name, exampleName) || exampleName == strconv.Itoa(index+1) {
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
