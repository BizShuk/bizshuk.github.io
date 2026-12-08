package main

import "fmt"

func main() {
	rawPath := "/home/user/Documents/../Pictures//./"
	fmt.Printf("SimplifyPath(%q) = %q\n", rawPath, SimplifyPath(rawPath))
}
