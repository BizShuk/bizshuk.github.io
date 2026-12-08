package main

import (
	"strconv"
)

// FizzBuzz [Divisibility Classification] returns the standard LeetCode 412 string slice representation from 1 to upperLimit.
func FizzBuzz(upperLimit int) []string {
	if upperLimit <= 0 {
		return []string{}
	}
	resultTokens := make([]string, upperLimit)
	for currentNumber := 1; currentNumber <= upperLimit; currentNumber++ {
		// [Divisibility Classification]
		isDivisibleByThree := currentNumber%3 == 0
		isDivisibleByFive := currentNumber%5 == 0

		switch {
		case isDivisibleByThree && isDivisibleByFive:
			resultTokens[currentNumber-1] = "FizzBuzz"
		case isDivisibleByThree:
			resultTokens[currentNumber-1] = "Fizz"
		case isDivisibleByFive:
			resultTokens[currentNumber-1] = "Buzz"
		default:
			resultTokens[currentNumber-1] = strconv.Itoa(currentNumber)
		}
	}
	return resultTokens
}
