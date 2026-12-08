package main

// FindOrder returns a topological ordering of courses, or nil if impossible due to a cycle.
func FindOrder(numCourses int, prerequisites [][]int) []int {
	adjacency := make([][]int, numCourses)
	inDegree := make([]int, numCourses)

	for _, pair := range prerequisites {
		course, prereq := pair[0], pair[1]
		adjacency[prereq] = append(adjacency[prereq], course)
		inDegree[course]++
	}

	queue := make([]int, 0, numCourses)
	for course := 0; course < numCourses; course++ {
		if inDegree[course] == 0 {
			queue = append(queue, course)
		}
	}

	order := make([]int, 0, numCourses)
	for len(queue) > 0 {
		current := queue[0]
		queue = queue[1:]
		order = append(order, current)

		for _, nextCourse := range adjacency[current] {
			inDegree[nextCourse]--
			if inDegree[nextCourse] == 0 {
				queue = append(queue, nextCourse)
			}
		}
	}

	if len(order) != numCourses {
		return nil
	}
	return order
}
