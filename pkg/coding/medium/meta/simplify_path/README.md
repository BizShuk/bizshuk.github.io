---
platform: leetcode
level: medium
company: meta
number: LC-71
time_complexity: O(N)
space_complexity: O(N)
---

# Simplify Path

- Business analogy: Normalize an arbitrary Unix file path containing redundant slashes, `.` current-dir references, and `..` parent-dir jumps into its canonical path.

## Problem

Given a string `rawPath` representing an absolute Unix-style path, simplify it into its canonical form.

- **Conditions**:
  - Canonical path must start with a single `'/'`.
  - Multiple consecutive slashes `'//'` collapse into a single `'/'`.
  - `'.'` refers to the current directory (no-op); `'..'` pops one directory level if not already at root.
  - Any other segment (including `'...'` or `'.hidden'`) is treated as a valid directory or file name.
  - No trailing `'/'` unless the canonical path is root `"/"`.
- **Flow**:
  1. Split `rawPath` by `'/'`.
  2. For each segment: skip `""` and `"."`; pop `stack` on `".."` (if non-empty); otherwise push segment onto `stack`.
  3. Join `stack` with `"/"` and prepend `"/"`.
- **What It Looks For**: The canonical Unix path string.

### Signature

```go
func SimplifyPath(rawPath string) string
```

### Constraints

- $1 \le \text{len}(\text{rawPath}) \le 3000$
- `rawPath` starts with `'/'` and consists of English letters, digits, `'.'`, `'/'`, or `'_'`.

### Worked Example

Input: `rawPath = "/home/user/Documents/../Pictures//./"`

```mermaid
flowchart LR
    S1["Push 'home', 'user', 'Documents'"] --> S2["'..': pop 'Documents'"]
    S2 --> S3["Push 'Pictures', skip '', '.' -> join '/home/user/Pictures'"]
```

- Output: `"/home/user/Pictures"`.

## 解題口訣

> **口訣:** 以 `'/'` 切分路徑段並用 stack 維護目前目錄: 遇空字串或 `'.'` 跳過, 遇 `'..'` 且 stack 非空則彈出, 其餘壓入, 最後補前導 `'/'` 串接.

## Sub-problems

1. Stack Directory Segment Normalizer -> `simplify_path.go` (`SimplifyPath`), $O(N)$ time, $O(N)$ space.

## Data Structures

| Structure | Stores | Why it fits | Cost |
| --- | --- | --- | --- |
| `stack` | `[]string` directory segments | LIFO pop on `..` | $O(N)$ space |

## Solving Direction

- Splitting on `'/'` and processing segments with a stack handles arbitrary nesting of `.` and `..` in a single linear pass.

## Composition

```mermaid
flowchart LR
    Client["main.go"] --> Entry["SimplifyPath"]
    Entry --> Stack["Segment Stack []string"]
```

## Edge Cases

- Root parent `/../`: stack stays empty, returns `"/"`.
- Multiple consecutive slashes `//`: empty segments ignored.
- Hidden files like `...` or `.hidden`: preserved as valid names.
