package main

import "fmt"

func main() {
	source := "ADOBECODEBANC"
	target := "ABC"
	fmt.Printf("MinWindow(%q, %q) = %q\n", source, target, MinWindow(source, target))
}
