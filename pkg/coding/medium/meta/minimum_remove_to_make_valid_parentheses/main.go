package main

import "fmt"

func main() {
	input := "lee(t(c)o)de)"
	fmt.Printf("MinRemoveToMakeValid(%q) = %q\n", input, MinRemoveToMakeValid(input))
}
