"""
Link: https://www.geeksforgeeks.org/problems/detect-cycle-in-a-directed-graph/1

Time Complexity:
- Indegree counting loop: O(V + E) — scans all V nodes and all E directed edges once.
- Stack setup: O(V) — scans V nodes once to collect nodes with indegree == 0.
- While loop: O(V + E) — pops each node at most once (V) and scans its outgoing edges (E total).
- Overall: O(V + E) + O(V) + O(V + E) = O(V + E).

Space Complexity:
- indegree list: O(V) — stores incoming edge count for V nodes.
- stack list: O(V) — holds at most V nodes at a time.
- Overall: O(V) + O(V) = O(V).

Concept:
- Kahn's Algorithm (Topological Sort): Repeatedly remove nodes with 0 incoming edges (indegree == 0). If not all nodes get processed, a cycle exists.
- Why it works:
  - Starting points: Nodes with indegree 0 have no prerequisites, so they cannot be blocked by any cycle.
  - Dependency removal: Removing a node reduces its neighbors' indegree by 1, unlocking new indegree 0 nodes layer by layer until all non-cycle nodes are processed.
  - Cycle trap: Every node inside a directed cycle has at least one incoming edge from another cycle node (indegree >= 1), so its indegree never drops to 0 and it never enters the stack (node_processed != n).
"""

def isCyclic(adj):
    
    n = len(adj)
    indegree = [0]*n
    
    for u in range(n):
        for v in adj[u]:
            indegree[v] += 1
            
    stack = [i for i in range(n) if indegree[i] == 0]
    
    node_processed = 0
    
    while stack:
        cur = stack.pop()
        node_processed += 1
        
        for nxt in adj[cur]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                stack.append(nxt)
                
    return False if node_processed == n else True
        
        
        
        
        