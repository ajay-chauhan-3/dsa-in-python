"""
Link: https://www.geeksforgeeks.org/problems/minimum-height-roots/1

Time Complexity:
- Degree array and initial leaf queue: O(V) (scans all V nodes once).
- Leaf trimming loop: O(V + E) (each of the V nodes enters and leaves the queue once, and each of the 2E edges is checked once).
- Overall: O(V) + O(V + E) = O(V + E) (since it is a tree, E = V - 1, so O(V)).

Space Complexity:
- degree array: O(V) (stores edge count for V nodes).
- queue: O(V) (holds at most V leaf nodes at once).
- Overall: O(V) + O(V) = O(V).

Concept:
- Onion Peeling / Leaf Trimming (Topological BFS):
  - Start from all outer leaf nodes (degree == 1) and remove them layer by layer until 1 or 2 center nodes remain.

- Why this logic works:
  - Center nodes minimize height:
    - A node sitting in the exact middle of the longest path has the smallest possible distance to the farthest leaf.
    - Outer leaves have the largest height, so they can never be the answer (unless n == 1).
  - Why stop at 1 or 2 nodes (total > 2):
    - Every tree has either 1 center (if longest path has odd nodes) or 2 centers (if longest path has even nodes).
    - Peeling outer layers equally from all sides shrinks the tree toward its exact center(s).
"""

from collections import deque

def minHeightRoot(adj):
    n = len(adj)

    if n == 1:
        return [0]

    degree = [len(adj[i]) for i in range(n)]
    q = deque([i for i in range(n) if degree[i] == 1])
    total = n

    while total > 2:
        n2 = len(q)

        for _ in range(n2):
            cur = q.popleft()
            for nxt in adj[cur]:
                degree[nxt] -= 1

                if degree[nxt] == 1:
                    q.append(nxt)
        total -= n2

    return list(q)