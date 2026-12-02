"""
Link: https://www.geeksforgeeks.org/problems/bipartite-graph/1

Time Complexity:
- Outer loop: O(V) — checks all V nodes once to handle disconnected components.
- BFS traversal: O(V + 2E) = O(V + E) — colors each node once (V) and scans all its neighbors (2E total).
- Overall: O(V) + O(V + E) = O(V + E).

Space Complexity:
- color list: O(V) — stores color (0, 1, or -1) for V nodes.
- BFS queue: O(V) — holds at most V nodes at a time.
- Overall: O(V) + O(V) = O(V).

Concept:
- Graph Coloring (2-Coloring with BFS): Assign alternating colors (0 and 1) to adjacent nodes using BFS; if two connected nodes ever get the same color, the graph is not bipartite.
- Why it works:
  - Two disjoint sets: A bipartite graph splits nodes into two groups (Color 0 and Color 1) where edges only go between different groups, never within the same group.
  - Opposite neighbor rule: Coloring every unvisited neighbor with 1 - color[cur] forces alternating colors along every path.
  - Odd cycle detection: Any conflict (color[nxt] == color[cur]) proves an odd-length cycle exists, making 2-coloring impossible.
"""

from collections import deque

def isBipartite(adj):
    n = len(adj)

    def checkBipartite(cur):
        q = deque([cur])
        color[cur] = 0

        while q:
            cur = q.popleft()

            for nxt in adj[cur]:
                if color[nxt] == color[cur]:
                    return False

                if color[nxt] == -1:
                    color[nxt] = 1 - color[cur]
                    q.append(nxt)

        return True

    color = [-1] * n

    for i in range(n):
        if color[i] == -1 and not checkBipartite(i):
            return False

    return True