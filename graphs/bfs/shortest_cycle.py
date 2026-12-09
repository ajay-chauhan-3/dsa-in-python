"""
Link: https://www.geeksforgeeks.org/problems/shortest-cycle/1

Time Complexity:
- Outer loop: O(V) (calls bfs_cycle once for each of the V nodes).
- Single bfs_cycle: O(V + E) (creates dist of size V, pops up to V nodes from queue, and checks 2E adjacency entries).
- Overall: V * O(V + E) = O(V^2 + V * E).

Space Complexity:
- dist array: O(V) (recreated per BFS call to store distance to V nodes).
- queue: O(V) (holds at most V node-parent pairs at once).
- Overall: O(V).

Concept:
- BFS from Every Node: Run unweighted BFS from each node u to find the shortest loop passing through u.

- How it works:
  - Track parent (cur, parent): Skip nxt == parent so a single undirected edge is not counted as a 2-edge loop.
  - Loop length (dist[nxt] + dist[cur] + 1): When BFS meets an already visited node nxt (not parent), two shortest paths from u connect through edge (cur, nxt).
  - Run from all nodes: Starting BFS from every node guarantees finding the true shortest cycle, even if one BFS hits a longer cross-edge first.
"""

from collections import deque

def shortCycle(adj):
    n = len(adj)

    def bfs_cycle(u):
        dist = [-1] * n
        dist[u] = 0

        q = deque([(u, -1)])  # node, its parent

        while q:
            cur, parent = q.popleft()

            for nxt in adj[cur]:
                if nxt == parent:
                    continue

                if dist[nxt] != -1:
                    return dist[nxt] + dist[cur] + 1

                if dist[nxt] == -1:
                    q.append((nxt, cur))
                    dist[nxt] = dist[cur] + 1

        return float('inf')

    min_len = float('inf')
    for i in range(n):
        min_len = min(min_len, bfs_cycle(i))

    return -1 if min_len == float('inf') else min_len