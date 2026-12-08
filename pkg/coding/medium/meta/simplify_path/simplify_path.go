package main

import "strings"

// SimplifyPath converts a Unix-style path into its canonical form.
func SimplifyPath(rawPath string) string {
	parts := strings.Split(rawPath, "/")
	stack := make([]string, 0, len(parts))

	for _, segment := range parts {
		switch segment {
		case "", ".":
			continue
		case "..":
			if len(stack) > 0 {
				stack = stack[:len(stack)-1]
			}
		default:
			stack = append(stack, segment)
		}
	}
	return "/" + strings.Join(stack, "/")
}
