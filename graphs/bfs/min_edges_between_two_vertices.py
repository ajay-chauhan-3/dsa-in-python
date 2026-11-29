
"""
Link: https://www.geeksforgeeks.org/problems/minimum-number-of-edges-between-two-vertices/1

Time Complexity: O(V + E)
- Each vertex is pushed/popped from the queue at most once (O(V)), and all its adjacent edges are scanned once (2E total across the graph), giving V + 2E = O(V + E).

Space Complexity: O(V)
- Uses a distance/visited array vis and a BFS queue q, each storing at most V vertices.

Concept:
- Run Breadth-First Search (BFS) starting from u to find the shortest path (minimum edges) to v in an unweighted graph.
- Why it works:
  - Level-by-level expansion: In an unweighted graph (every edge has weight 1), BFS explores nodes in increasing order of distance from u (distance 0, then 1, then 2, ...).
  - First visit is optimal: Because nodes are visited strictly by shortest distance, the first time v is reached guarantees the minimum number of edges, so we return vis[v] immediately.
"""

# Solution 1
from collections import deque
def minEdges(adj, u, v):
    
    n = len(adj)
    vis = [-1]*n  # will act as visited node as well as keep distance in it
    vis[u] = 0
    q = deque([u])
    
    while q:
        node = q.popleft()
        
        if node == v:
            return vis[v]
            
        for neighour in adj[node]:
            if vis[neighour] == -1:
                q.append(neighour)
                vis[neighour] = vis[node]+1            
    return -1

# Solution 2
from collections import deque
def minEdges(adj, u, v):
    
    n = len(adj)    
    vis = [0]*n

    vis[u] = 1
    q = deque([(0,u)])
    distance = 0
    
    while q:
        distance,node = q.popleft()
        
        if node == v:
            return distance
            
        for neighour in adj[node]:
            if not vis[neighour]:
                q.append((distance+1,neighour))
                vis[neighour] = 1            
    return -1