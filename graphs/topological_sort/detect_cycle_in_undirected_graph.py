"""
Link: https://www.geeksforgeeks.org/problems/detect-cycle-in-an-undirected-graph/1

Time Complexity:
- Degree counting loop: O(V + 2E) = O(V + E) — checks all V nodes and scans all 2E neighbor entries (each edge is stored twice).
- Stack initialization: O(V) — scans V nodes once to collect degree <= 1 nodes.
- While loop: O(V + 2E) = O(V + E) — pops each node at most once (V) and checks all its neighbors (2E total).
- Overall: O(V + E) + O(V) + O(V + E) = O(V + E).

Space Complexity:
- degree list: O(V) — stores degree of V nodes.
- stack list: O(V) — holds at most V nodes.
- Overall: O(V) + O(V) = O(V).

Concept:
- Use Kahn's Algorithm (degree peeling) to remove all leaf/end nodes (degree <= 1) layer by layer; if any nodes remain unprocessed, they form a cycle.
- Why it works:
  - Leaf nodes cannot be in a cycle: Any node with degree 0 or 1 is a dead end, so it can never be part of a loop.
  - Peeling effect: Removing a leaf reduces its neighbor's degree by 1, turning inner tree branches into new leaves (degree == 1) until all non-cycle nodes are removed.
  - Cycle trap: Every node inside a cycle always has at least 2 connections to other cycle nodes (degree >= 2), so their degree never drops to 1 and they never enter the stack (processed != n).
"""

# Solution 1: Kahn's Algorithm (Degree Peeling)

def isCycle(adj):
    n = len(adj)
    degree = [0] * n

    for i in range(n):
        for j in adj[i]:
            degree[j] += 1

    stack = [i for i in range(n) if degree[i] <= 1]
    processed = 0

    while stack:
        i = stack.pop()
        processed += 1

        for j in adj[i]:
            degree[j] -= 1
            if degree[j] == 1:
                stack.append(j)

    return processed != n


# Solution 2: DFS with Parent Tracking
# Time Complexity:
# - Outer loop: O(V) — scans all V nodes once for disconnected components.
# - DFS traversal: O(V + 2E) = O(V + E) — visits each unvisited node once (V) and scans all its neighbors (2E total).
# - Overall: O(V) + O(V + E) = O(V + E).

# Space Complexity:
# - vis list: O(V) — stores visited status of V nodes.
# - Recursion stack: O(V) — goes up to V calls deep in a straight-line graph.
# - Overall: O(V) + O(V) = O(V).

def isCycle(adj):
    n = len(adj)
    vis = [0] * n

    def dfs(i, p):
        if vis[i]:
            return True

        vis[i] = 1
        for j in adj[i]:
            if j == p:
                continue
            if dfs(j, i):
                return True

        return False

    for i in range(n):
        if not vis[i]:
            if dfs(i, -1):
                return True

    return False