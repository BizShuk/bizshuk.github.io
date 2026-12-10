package main

import "fmt"

func main() {
	fmt.Printf("CanFinish(4, [[1,0],[2,0],[3,1],[3,2]]) = %v\n",
		CanFinish(4, [][]int{{1, 0}, {2, 0}, {3, 1}, {3, 2}}))
	fmt.Printf("CanFinish(2, [[1,0],[0,1]]) = %v\n",
		CanFinish(2, [][]int{{1, 0}, {0, 1}}))
}
