---
platform: leetcode
level: medium
company: google
number: LC-207
time_complexity: easy O(V * (V + E)) -> hard O(V + E)
space_complexity: O(V + E)
---

# Course Schedule

- Business analogy: Given a directed dependency graph of build targets or microservices, verify whether a cycle-free execution order exists.

## Problem

There are `courseCount` courses labeled `0` to `courseCount - 1`, and a list of `prerequisites` where each pair `[course, pre]` means `pre` must be completed before `course`. Return `true` if it is possible to finish all courses.

- **Conditions**:
  - Each edge `[course, pre]` represents a directed dependency `pre -> course`.
  - A schedule is impossible if and only if the directed graph contains at least one cycle.
- **Flow**:
  1. Build adjacency list `adj[pre]` and `inDegree[course]` counts.
  2. Push all courses with `inDegree == 0` into a FIFO queue.
  3. Pop each `currentCourse`, increment `completedCount`, and decrement `inDegree[nextCourse]` for each neighbor; enqueue neighbors that reach `0`.
  4. Return `completedCount == courseCount`.
- **What It Looks For**: A boolean indicating whether all `courseCount` courses can be completed without hitting a dependency cycle.

### Signature

```go
func CanFinish(courseCount int, prerequisites [][]int) bool
```

### Constraints

- $1 \le \text{courseCount} \le 2000$
- $0 \le \text{len}(\text{prerequisites}) \le 5000$
- $0 \le \text{course}, \text{pre} < \text{courseCount}$

### Worked Example

Input: `courseCount = 4`, `prerequisites = [[1,0], [2,0], [3,1], [3,2]]`

```mermaid
flowchart LR
    C0["0 (indeg=0)"] --> C1["1 (indeg=1 -> 0)"]
    C0 --> C2["2 (indeg=1 -> 0)"]
    C1 --> C3["3 (indeg=2 -> 0)"]
    C2 --> C3
```

- Order peeled: `0 -> 1, 2 -> 3` (`completedCount = 4 == courseCount`) -> Output: `true`.

### Go 參考實作

```go
func CanFinish(courseCount int, prerequisites [][]int) bool {
	adj := make([][]int, courseCount)
	inDegree := make([]int, courseCount)
	for _, pair := range prerequisites {
		course, pre := pair[0], pair[1]
		adj[pre] = append(adj[pre], course) // pre -> course
		inDegree[course]++
	}

	queue := make([]int, 0, courseCount)
	for i := 0; i < courseCount; i++ {
		if inDegree[i] == 0 {
			queue = append(queue, i) // 入度為 0 代表沒有先修限制
		}
	}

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
```

## 解題口訣

> **口訣:** 先修指向後修, 入度為零進佇列; 每修完一門扣鄰居, 全數修完就無環.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `adj` | `[][]int` adjacency list | fast outgoing neighbor traversal | $O(V + E)$ space |
| `inDegree` | `[]int` prerequisite counts | identifies unlocked courses in $O(1)$ | $O(V)$ space |
| `queue` | `[]int` BFS frontier | processes unlocked courses in topological order | $O(V)$ space |

## Solving Direction

- A finite directed graph is acyclic (a DAG) if and only if Kahn's BFS topological sort visits all `courseCount` vertices.
- Running a separate DFS from each node without memoizing states degrades to $O(V \cdot (V + E))$; Kahn's BFS visits each node and edge once in $O(V + E)$.

## Sub-problems

1. Dependency Graph & Kahn's Cycle Detection -> `course_scheduler.go` (`CourseScheduler.CanFinish`), $O(V + E)$ time, $O(V + E)$ space.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["CanFinish"]
    Entry --> Scheduler["CourseScheduler"]
    Scheduler --> Adj["adj + inDegree"]
    Scheduler --> BFS["Kahn's BFS Queue"]
```

## Edge Cases

- `prerequisites` is empty: returns `true` immediately.
- Direct 2-node cycle `[[1,0],[0,1]]`: both nodes have `inDegree = 1`, queue starts empty, returns `false`.
- Disconnected components with one cyclic component: `completedCount < courseCount`, returns `false`.
