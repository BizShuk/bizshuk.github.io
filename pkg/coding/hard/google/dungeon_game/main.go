package main

import "fmt"

func main() {
	dungeon := [][]int{
		{-2, -3, 3},
		{-5, -10, 1},
		{10, 30, -5},
	}
	fmt.Printf("CalculateMinimumHP = %d\n", CalculateMinimumHP(dungeon))
}
