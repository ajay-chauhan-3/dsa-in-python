"""
Link: https://www.geeksforgeeks.org/problems/minimum-weight-cycle/1

Time Complexity:
- Outer loops : O(V + E) — scans all V adjacency lists and 2E directed entries.
- Dijkstra calls: E calls total (triggered once per undirected edge when u < v), each taking O(V + E * log E) 
— initializes cost of size V (O(V)) and relaxes at most 2E edges with O(log E) heap operations.
- Overall: O(V + E) + E * O(V + E * log E) = O(V * E + E^2 * log E) (where V = vertices, E = undirected edges, and E >= 3 since a cycle exists).

Space Complexity:
- cost list: O(V) — recreated inside each Dijkstra call to store shortest distance to V vertices.
- heap list: O(E) — holds at most 2E entries in the priority queue before lazy deletion.
- Overall: O(V + E).

Concept:
- Edge Removal + Dijkstra: For every undirected edge (u, v) with weight w, temporarily block that direct edge and find the shortest alternate path from u to v, adding w back completes the smallest cycle containing edge (u, v).
- Avoiding duplicate checks (if u < v): Since the graph is undirected, each edge appears twice in adj (once in adj[u] and once in adj[v]). Checking u < v runs Dijkstra once per unique edge instead of twice.
- Blocking only the target edge: Inside Dijkstra, skipping (cur_node == start and nxt_node == end and nxt_wt == weight) in both directions blocks the single direct edge while still allowing parallel edges of different weights if any exist.
"""

from heapq import heappush, heappop


def findMinCycle(adj):
    n = len(adj)
    INF = float('inf')

    def dijkstra(start, end, weight):
        heap = [(0, start)]
        cost = [INF] * n
        cost[start] = 0

        while heap:
            cur_wt, cur_node = heappop(heap)

            if cur_wt > cost[cur_node]:
                continue

            if cur_node == end:
                return cost[end] + weight

            for nxt_node, nxt_wt in adj[cur_node]:
                if (
                    (cur_node == start and nxt_node == end and nxt_wt == weight)
                    or (cur_node == end and nxt_node == start and nxt_wt == weight)
                ):
                    continue

                new_cost = cur_wt + nxt_wt

                if new_cost < cost[nxt_node]:
                    heappush(heap, (new_cost, nxt_node))
                    cost[nxt_node] = new_cost

        return INF

    min_cycle_cost = INF
    for u in range(n):
        for v, w in adj[u]:
            if u < v:
                cycle_cost = dijkstra(u, v, w)
                min_cycle_cost = min(min_cycle_cost, cycle_cost)

    return min_cycle_cost