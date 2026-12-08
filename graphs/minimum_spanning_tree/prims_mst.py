"""
Link: https://www.geeksforgeeks.org/problems/minimum-spanning-tree/1

Time Complexity:
- Visited array setup: O(V) — creates inST list of size V.
- Prim's traversal (while heap): O(V + E * log E) — pops each of the V nodes once for the MST (O(V)), and pushes at most one entry per edge (up to 2E entries for undirected edges), with each heappush/heappop taking O(log E).
- Overall: O(V + E * log E) (where V = vertices, E = undirected edges).

Space Complexity:
- inST list: O(V) — tracks whether each of the V vertices is already added to the MST.
- heap list: O(E) — holds at most 2E entries in the priority queue before lazy deletion.
- Overall: O(V + E).

Concept:
- Prim's Algorithm (Greedy Node-by-Node Tree Growth): Start from any node and repeatedly pick the cheapest edge that connects an already-added node to a new unvisited node.

- What is a Minimum Spanning Tree (MST)?
  - It is the part of a graph that connects all V nodes using the minimum possible number of edges (V - 1 edges, no loops/cycles) such that the total sum of those edge weights is as small as possible.

- Why Prim's Algorithm works:
  - Always pick the cheapest bridge: At any step, we have a group of nodes already inside our tree (inST[node] == 1) and the remaining nodes outside. The min-heap always gives the lowest-weight edge connecting inside to outside, which is guaranteed to be safe to add without wasting weight.
  - Skip stale entries (if inST[node]: continue): Because a node can be pushed multiple times with different edge weights before it is popped, the first pop is always the cheapest connection; any later pops for that same node are skipped.
  - Exact V - 1 edges selected: Starting with weight 0 at node 0, the remaining V - 1 nodes each add one cheapest edge when first popped, forming the complete MST.
"""

from heapq import heappush, heappop

def primMST(adj):
    inST = [0] * len(adj)  # act as visited array

    res = 0
    heap = [(0, 0)]  # (weight, node)

    while heap:
        wt, node = heappop(heap)
        if inST[node]:
            continue

        inST[node] = 1
        res += wt

        for u, w in adj[node]:
            if inST[u] == 0:
                heappush(heap, (w, u))

    return res