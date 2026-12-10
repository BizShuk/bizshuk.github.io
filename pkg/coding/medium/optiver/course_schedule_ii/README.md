---
platform: leetcode
level: medium
company: optiver
number: LC-210
time_complexity: O(V + E)
space_complexity: O(V + E)
---

# Course Schedule II

- Business analogy: In a trading build/deployment DAG, resolve a valid topological execution order for `numCourses` tasks given directed prerequisite dependencies, or abort if a cyclic dependency exists.

## Problem

Given `numCourses` labeled `0` to `numCourses - 1` and a list of `prerequisites` pairs `[course, prereq]` (meaning `prereq` must be completed before `course`), find an ordering to complete all courses.

- **Conditions**:
  - Every `[course, prereq]` pair requires `prereq` to appear before `course` in the output.
  - Multiple valid orderings may exist; returning any valid ordering is accepted.
  - If a cycle makes completion impossible, return an empty slice (`nil`).
- **Flow**:
  1. Build directed `adjacency[prereq]` lists and compute `inDegree[course]` for each course.
  2. Enqueue all courses with `inDegree == 0` into a BFS queue.
  3. Pop each course, append it to `order`, decrement `inDegree` of its dependents, and enqueue any dependent whose `inDegree` reaches `0`.
  4. Return `order` if `len(order) == numCourses`, otherwise `nil`.
- **What It Looks For**: An `[]int` slice of length `numCourses` representing a valid topological order, or `nil` if impossible.

### Signature

```go
func FindOrder(numCourses int, prerequisites [][]int) []int
```

### Constraints

- $1 \le \text{numCourses} \le 2000$
- $0 \le \text{len}(\text{prerequisites}) \le \text{numCourses} \times (\text{numCourses} - 1)$
- All pairs `[course, prereq]` are distinct.

### Worked Example

Input: `numCourses = 4`, `prerequisites = [[1,0],[2,0],[3,1],[3,2]]`

```mermaid
flowchart LR
    C0["0 (in=0)"] --> C1["1 (in=1)"]
    C0 --> C2["2 (in=1)"]
    C1 --> C3["3 (in=2)"]
    C2 --> C3
```

- Queue starts with `[0]`, unlocks `1` and `2`, which together unlock `3` -> `[0, 1, 2, 3]`.

## 解題口訣

> **口訣:** 建鄰接表與入度陣列 `inDegree`, 將所有入度為 0 的節點入列進行 Kahn BFS 拓撲排序; 出列計數若等於 `numCourses` 回傳序列, 否則代表有環回傳 `nil`.

## Sub-problems

1. Kahn BFS Topological Sort -> `course_schedule_ii.go` (`FindOrder`), $O(V + E)$ time, $O(V + E)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `adjacency` | `[][]int` | directed edges `prereq -> course` | $O(V + E)$ space |
| `inDegree` | `[]int` | tracks remaining prerequisites per course | $O(V)$ space |
| `queue` | `[]int` | BFS queue of zero in-degree courses | $O(V)$ space |

## Solving Direction

- Kahn's algorithm processes nodes in dependency-ready order and naturally detects cycles whenever fewer than `numCourses` nodes are emitted.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["FindOrder"]
    Entry --> Graph["adjacency & inDegree"]
    Graph --> BFS["Kahn Queue"]
```

## Edge Cases

- Cycle in prerequisites: return `nil`.
- No prerequisites (`len(prerequisites) == 0`): return `[0..numCourses-1]`.
