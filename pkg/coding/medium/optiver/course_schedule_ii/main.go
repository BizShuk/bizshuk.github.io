package main

import "fmt"

func main() {
	numCourses := 4
	prerequisites := [][]int{{1, 0}, {2, 0}, {3, 1}, {3, 2}}
	fmt.Printf("FindOrder(%d, %v) = %v\n", numCourses, prerequisites, FindOrder(numCourses, prerequisites))
}
