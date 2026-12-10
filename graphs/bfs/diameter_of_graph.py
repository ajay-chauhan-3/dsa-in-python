"""
Link: https://www.geeksforgeeks.org/problems/diameter-of-a-graph/1

Time Complexity:
- First BFS from node 0: O(V + E) (builds dist of size V, visits V nodes once, scans 2E edges).
- Second BFS from last_node: O(V + E) (visits V nodes once, scans 2E edges).
- Overall: O(V + E) + O(V + E) = O(V + E) (where V = vertices, E = undirected edges).

Space Complexity:
- dist array: O(V) (stores distance for V nodes).
- queue: O(V) (holds at most V nodes at once).
- Overall: O(V) + O(V) = O(V).

Concept:
- Two-Pass BFS (Double BFS):
  - First BFS from any node finds one endpoint (last_node) of the longest path.
  - Second BFS from that endpoint finds the other endpoint and gives the diameter.

- Why this logic works:
  - In a tree (acyclic connected graph), the farthest node from any starting point is guaranteed to be one end of the longest path.
  - Because BFS visits nodes level by level, the very last node popped from the queue is at the maximum distance.
  - Running a second BFS from that extreme endpoint covers the full length to the opposite end.
  - Note: This 2-BFS trick only gives the exact answer for trees (V - 1 edges). On general graphs with cycles, it acts as a fast heuristic rather than an exact guarantee.
"""

from collections import deque

def diameter(adj):
    n = len(adj)

    def bfs(i):
        dist = [-1] * n
        dist[i] = 0
        q = deque([i])

        while q:
            cur = q.popleft()

            for nxt in adj[cur]:
                if dist[nxt] == -1:  # not visited
                    q.append(nxt)
                    dist[nxt] = dist[cur] + 1

        return cur, dist[cur]

    last_node, _ = bfs(0)
    _, dia = bfs(last_node)

    return dia