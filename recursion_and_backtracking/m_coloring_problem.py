"""
Link: https://www.geeksforgeeks.org/problems/m-coloring-problem-1587115620/1

Time Complexity:
- Recursive calls: O(M^V) — each of the V vertices tries up to M colors, forming a decision tree of depth V and branching factor M.
- Safety check (is_safe): O(V) per call — scans all adjacent neighbors of the current vertex (at most V - 1 neighbors).
- Overall: O(V * M^V) (exponential worst case, pruned early by is_safe).

Space Complexity:
- color list: O(V) — stores assigned color for V vertices.
- Recursion stack: O(V) — goes at most V calls deep (from vertex 0 to V).
- Overall: O(V) + O(V) = O(V).

Concept:
- Backtracking (M-Coloring): Try assigning colors 0 to m - 1 to vertices one by one (from 0 to V - 1), undoing the choice whenever a dead end is hit.
- Why it works:
  - Safe placement: Before coloring vertex cur with color c, is_safe checks all neighbors to ensure none already use c.
  - Backtrack on failure: If a chosen color leads to no valid coloring for future vertices, resetting color[cur] = -1 undoes the move and tries the next color.
  - Base case: Reaching cur == n means all V vertices are colored safely without conflict, returning True.
"""

def graphColoring(adj, m):
    n = len(adj)
    color = [-1] * n

    def is_safe(cur, c):
        for nxt in adj[cur]:
            if c == color[nxt]:
                return False
        return True

    def dfs(cur):
        if cur == n:
            return True

        old_color = color[cur]
        for c in range(m):
            if is_safe(cur, c):
                color[cur] = c
                if dfs(cur + 1):
                    return True

                color[cur] = old_color

        return False

    return dfs(0)