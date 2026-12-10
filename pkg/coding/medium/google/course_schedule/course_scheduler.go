package main

// CourseScheduler [Topological Sort] verifies whether a prerequisite DAG is cycle-free.
type CourseScheduler struct{}

// NewCourseScheduler creates a scheduler using Kahn's BFS topological sort.
func NewCourseScheduler() *CourseScheduler {
	return &CourseScheduler{}
}

// CanFinish [Cycle Detection] returns true if all courseCount courses can be completed.
func (s *CourseScheduler) CanFinish(courseCount int, prerequisites [][]int) bool {
	// [Graph Construction] Build adjacency list and in-degree counts.
	adj := make([][]int, courseCount)
	inDegree := make([]int, courseCount)
	for _, pair := range prerequisites {
		course, pre := pair[0], pair[1]
		adj[pre] = append(adj[pre], course)
		inDegree[course]++
	}

	// [Zero In-Degree Frontier] Enqueue courses with no prerequisites.
	queue := make([]int, 0, courseCount)
	for i := 0; i < courseCount; i++ {
		if inDegree[i] == 0 {
			queue = append(queue, i)
		}
	}

	// [Kahn's BFS] Peel unlocked courses and verify all nodes are visited.
	completedCount := 0
	for len(queue) > 0 {
		current := queue[0]
		queue = queue[1:]
		completedCount++

		for _, nextCourse := range adj[current] {
			inDegree[nextCourse]--
			if inDegree[nextCourse] == 0 {
				queue = append(queue, nextCourse)
			}
		}
	}
	return completedCount == courseCount
}

// CanFinish exposes the top-level judge signature.
func CanFinish(courseCount int, prerequisites [][]int) bool {
	return NewCourseScheduler().CanFinish(courseCount, prerequisites)
}
