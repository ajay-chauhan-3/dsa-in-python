"""
Link: https://www.geeksforgeeks.org/problems/shortest-path-with-at-most-k-nodes/1

Time Complexity:
- Graph & cost table setup: O(V * K + E) 
    - builds adj for V vertices and E edges (O(V + E))
    - initializes a V x (K + 2) cost table (O(V * K)).
- Modified Dijkstra (while heap): O(E * K * log(E * K)) 
    - each of the E edges can relax and push a new state across at most K + 1 edge levels (O(E * K) total pushes/pops), and each heap operation takes O(log(E * K)) because stale entries remain in the heap until popped.
- Overall: O(V * K + E * K * log(E * K)) (where V = vertices, E = edges, K = max intermediate stops).

Space Complexity:
- adj list: O(V + E) — stores V lists and E directed weighted edges.
- cost 2D table: O(V * K) — stores minimum cost for V vertices across 0 to K + 1 edges used.
- heap list: O(E * K) — holds at most O(E * K) tuples in the priority queue before lazy deletion.
- Overall: O(V * K + E * K).

Concept:
- State-Space Dijkstra (2D Dijkstra with Edge Count): Run Dijkstra's algorithm where each state is (cost, edges_used, node) instead of just (cost, node).

- Why standard 1D Dijkstra fails here:
  - In normal Dijkstra, if a node is already visited with a lower cost, any later path with a higher cost is ignored.
  - With a stop limit K, a cheaper path might use too many stops and get stuck before reaching dst, while a slightly more expensive path might use fewer stops and actually reach dst within K stops.
  - Therefore, a state must track BOTH which node we are at AND how many edges (t) were used to reach it.

- Why it works:
  - Stops to edges conversion: At most K intermediate nodes means at most K + 1 edges (so valid edge counts t are 0 to K + 1, requiring array size K + 2).
  - 2D cost table (cost[node][t]): Tracks the cheapest cost to reach node using exact t edges. A higher-cost path is still kept if it reaches node in fewer edges (smaller t).
  - Greedy early exit: Because the min-heap always pops the smallest cost c first, the very first time cur == dst is popped (with t <= K + 1), c is guaranteed to be the minimum valid cost.
"""

from heapq import heappush, heappop
def findCheapestCost(V, edges, src, dst, k):
    adj = [[] for _ in range(V)]

    for u, v, w in edges:
        adj[u].append((v, w))

    cost = [[float('inf')] * (k + 2) for _ in range(V)]

    heap = [(0, 0, src)]
    cost[src][0] = 0

    while heap:
        c, t, cur = heappop(heap)

        if t >= k + 2:
            continue

        if cur == dst:
            return c

        if c > cost[cur][t]:
            continue

        for nxt, w in adj[cur]:
            new_c = c + w
            if t + 1 < k + 2 and new_c < cost[nxt][t + 1]:
                cost[nxt][t + 1] = new_c
                heappush(heap, (new_c, t + 1, nxt))

    return -1