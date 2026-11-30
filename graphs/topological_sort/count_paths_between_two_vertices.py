"""
Link: https://www.geeksforgeeks.org/problems/possible-paths-between-2-vertices-1587115620/1

Time Complexity: O(V + E)
- Counting incoming edges (indegree) checks all V nodes and E edges once: O(V + E).
- The while loop pops each of the V nodes once and checks each of the E edges once, giving O(V + E).

Space Complexity: O(V)
- Uses three lists (indegree, ways, and stack), each holding at most V nodes.

Concept:
- Use Topological Sort (Kahn's Algorithm) to count all paths from u to v in a DAG.
- Why it works:
  - Right order: To reach any node x, we must first finish all nodes pointing into x. 
  - Topological sort makes sure every parent node is solved before its child node.
  - Complete count: A node 'cur' enters the stack only when its indegree is 0.
  - which means all incoming paths to 'cur' are already added in ways[cur]. 
  - Passing ways[cur] to the next node nxt gives the exact path count without missing any path.
"""

from typing import List


# Solution 1: Topological Sort (Kahn's Algorithm)

def countPaths(adj, u, v):
    n = len(adj)
    mod = 10**9 + 7

    indegree = [0] * n
    for x in range(n):
        for y in adj[x]:
            indegree[y] += 1

    ways = [0] * n
    ways[u] = 1

    stack = [i for i in range(n) if indegree[i] == 0]

    while stack:
        cur = stack.pop()

        for nxt in adj[cur]:
            ways[nxt] = (ways[nxt] + ways[cur]) % mod
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                stack.append(nxt)

    return ways[v] % mod


# Solution 2: DFS + Memoization
# Time Complexity: O(V + E) — each of the V nodes is solved once, checking its outgoing edges (total E edges).
# Space Complexity: O(V) — uses dp list of size V and recursion stack up to V deep.

def countPaths(adj, u, v):
    dp = [-1] * len(adj)
    mod = 10**9 + 7

    def dfs(i):
        if i == v:
            return 1

        if dp[i] != -1:
            return dp[i]

        path = 0
        for j in adj[i]:
            path = (path + dfs(j)) % mod

        dp[i] = path
        return path

    return dfs(u) % mod