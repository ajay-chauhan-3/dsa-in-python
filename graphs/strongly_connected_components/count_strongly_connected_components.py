"""
Link: https://www.geeksforgeeks.org/problems/strongly-connected-components-kosarajus-algo/1

Time Complexity:
- First DFS (finish-time ordering): O(V + E) — visits all V nodes once and scans all E directed edges once.
- Graph reversal (building rev_adj): O(V + E) — creates V empty lists and inserts each of the E edges in reverse direction.
- Second DFS (counting SCCs): O(V + E) — pops V nodes from order and traverses each unvisited SCC across all V nodes and E reversed edges once.
- Overall: O(V + E) + O(V + E) + O(V + E) = O(V + E).

Space Complexity:
- order list & vis list: O(V) — each stores at most V nodes.
- rev_adj list: O(V + E) — stores V lists and E reversed edges.
- Recursion stack: O(V) — goes at most V calls deep in a straight-line graph.
- Overall: O(V) + O(V + E) + O(V) = O(V + E).

Concept:
- Kosaraju's Algorithm (Two-Pass DFS + Edge Reversal): Sort nodes by DFS finish time on the original graph, reverse all edges, then run DFS in reverse finish order to isolate and count each Strongly Connected Component (SCC).
- Core Intuition (How to think about it):
  - Problem with normal DFS: If DFS starts from an upstream SCC (say SCC1 -> SCC2), it leaks across the bridge edge into SCC2 and merges two separate components into one.
  - Fix: Always start DFS from a "sink" SCC (an SCC with no outgoing edges to other unvisited SCCs) so DFS stays trapped inside that single SCC.
- Why it works:
  1. Why DFS finish-time stack (order) on the original graph:
     - When there is an edge from SCC1 -> SCC2, DFS starting inside SCC1 finishes all of SCC2 before finishing SCC1.
     - Therefore, the node with the latest finish time (top of the order stack) is guaranteed to belong to a "source" SCC (an SCC with no incoming edges from outside).
  2. Why not Kahn's Algorithm (indegree):
     - An SCC is a cycle (or group of cycles), so every node inside it has indegree >= 1. Kahn's algorithm gets stuck at indegree > 0 and never visits cyclic nodes, whereas DFS visits every node and records finish times even inside cycles.
  3. Why reverse all edges (rev_adj):
     - Reversing every edge flips the direction between components (SCC1 -> SCC2 becomes SCC1 <- SCC2), turning the "source" SCC (top of stack) into a "sink" SCC with zero outgoing edges to other components.
     - Meanwhile, internal cycles inside any SCC stay strongly connected even after reversing edges (u <-> v stays u <-> v).
     - Running DFS from the top of order on rev_adj explores the entire current SCC and gets completely blocked from leaking into any other SCC, counting one exact SCC per DFS call.
"""

def countSCC(adj):
    n = len(adj)
    order = []
    vis = [0] * n

    def topological_dfs(u):
        if vis[u]:
            return
        vis[u] = 1

        for v in adj[u]:
            topological_dfs(v)

        order.append(u)

    for i in range(n):
        if not vis[i]:
            topological_dfs(i)

    rev_adj = [[] for _ in range(n)]

    for u in range(n):
        for v in adj[u]:
            rev_adj[v].append(u)

    def dfs(u):
        if vis[u]:
            return
        vis[u] = 1
        for v in rev_adj[u]:
            dfs(v)

    vis = [0] * n
    scc = 0

    while order:
        u = order.pop()

        if vis[u]:
            continue

        dfs(u)
        scc += 1

    return scc