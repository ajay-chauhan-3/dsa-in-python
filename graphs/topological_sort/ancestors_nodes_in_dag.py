"""
Link: https://www.geeksforgeeks.org/problems/ancestor-nodes-in-dag/1

Time Complexity:
- Indegree counting loop: O(V + E) — scans all V vertices and all E directed edges once.
- Stack setup: O(V) — scans V vertices to collect nodes with indegree == 0.
- Topological traversal & ancestor merging: O(V + V * E) — pops each vertex once (O(V)) and processes all E edges; across each edge u -> v, merging res[u] (up to V ancestors) into res[v] takes O(V), totaling O(V * E).
- Sorting ancestor sets: O(V^2 log V) — each of the V vertices holds at most V - 1 ancestors, and sorting each list takes O(V log V).
- Overall: O(V + E) + O(V) + O(V + V * E) + O(V^2 log V) = O(V + V * E + V^2 log V).

Space Complexity:
- res sets: O(V^2) — stores up to V - 1 ancestors for each of the V vertices (V*(V-1)/2 total entries in a chain DAG).
- indegree & stack lists: O(V) — each holds at most V elements.
- Overall: O(V^2) + O(V) = O(V^2).

Concept:
- Topological Sort (Kahn's Algorithm) + Set Propagation: Process nodes in topological order so every parent's complete ancestor set is finalized before passing it down to its children.
- Why it works:
  - Topological order guarantee: A node u is popped only after all its incoming edges have been processed, meaning res[u] already contains every ancestor of u.
  - Transitive ancestor passing: For every directed edge u -> v, u itself is a direct parent of v (res[v].add(u)), and every ancestor of u is also an ancestor of v (res[v].update(res[u])).
  - Deduplication & sorting: Storing ancestors in a set avoids duplicates from multiple paths, and sorting at the end produces the required ascending order.
"""


# Solution 1: Topological Sort + Ancestor Set Propagation

def findAncestors(adj):
    n = len(adj)
    indegree = [0] * n

    for u in range(n):
        for v in adj[u]:
            indegree[v] += 1

    stack = [i for i in range(n) if indegree[i] == 0]
    res = [set() for _ in range(n)]

    while stack:
        u = stack.pop()

        for v in adj[u]:
            res[v].add(u)
            res[v].update(res[u])
            indegree[v] -= 1
            if indegree[v] == 0:
                stack.append(v)

    return [sorted(u) for u in res]


# Solution 2: DFS from Every Node (Ascending Order Preserved Naturally)
# Time Complexity:
# - Outer loop + DFS traversals: O(V * (V + E)) = O(V^2 + V * E) — resets vis of O(V) and runs a full DFS of O(V + E) starting from each of the V vertices.
# - Overall: O(V^2 + V * E).
# Space Complexity:
# - res list: O(V^2) — stores up to V - 1 ancestors for each of the V vertices.
# - vis list & recursion stack: O(V) — reused per DFS run, reaching at most V recursion depth.
# - Overall: O(V^2) + O(V) = O(V^2).

def findAncestors(adj):
    n = len(adj)
    res = [[] for _ in range(n)]

    def dfs(u, p):
        if vis[u]:
            return

        vis[u] = 1

        for v in adj[u]:
            if not vis[v]:
                res[v].append(p)
                dfs(v, p)

    for i in range(n):
        vis = [0] * n
        dfs(i, i)

    return res