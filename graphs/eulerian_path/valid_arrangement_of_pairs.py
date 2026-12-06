"""
Link: https://leetcode.com/problems/valid-arrangement-of-pairs/

Time Complexity:
- Graph & degree setup: O(E) — scans all E pairs once to build adj, indegree, and outdegree.
- Finding start node: O(E) — scans at most E + 1 unique numbers in outdegree to find outdegree - indegree == 1.
- Hierholzer's traversal (while stack): O(E) — pushes and pops each of the E edges once, and pops each node in the path once (E + 1 pops total).
- Building final pairs (out): O(E) — scans res of length E + 1 backward once to create E pairs.
- Overall: O(E) + O(E) + O(E) + O(E) = O(E) (where E = len(pairs)).

Space Complexity:
- adj, indegree, outdegree: O(E) — stores E edges and at most E + 1 unique numbers.
- stack & res lists: O(E) — holds at most E + 1 numbers at any time.
- out list: O(E) — stores E result pairs.
- Overall: O(E).

Concept:
- Eulerian Path (Hierholzer's Algorithm): Treat each number as a graph node and each pair [u, v] as a directed edge u -> v; find a continuous path that uses every edge exactly once.

- What are Eulerian Path & Eulerian Circuit?
  - Eulerian Path: A path in a graph that visits every edge exactly once (no edge is skipped, no edge is repeated). Start and end nodes can be different.
  - Eulerian Circuit: An Eulerian Path that starts and ends at the exact same node (forming a closed loop that covers every edge once).

- How to recognize Eulerian Path here:
  - Normal DFS/BFS visits every NODE once, whereas this problem asks to use every PAIR (EDGE) once in a chain where the end of one pair equals the start of the next.
  - Visiting every edge in a graph exactly once is the direct definition of an Eulerian Path.

- Conditions for Directed Eulerian Path / Circuit:
  1. Eulerian Circuit (Closed Loop): Every node has equal incoming and outgoing edges (outdegree == indegree). Any node can be the start node.
  2. Eulerian Path (Open Chain):
     - Exactly one start node has 1 extra outgoing edge (outdegree - indegree == 1).
     - Exactly one end node has 1 extra incoming edge (indegree - outdegree == 1).
     - All middle nodes have equal incoming and outgoing edges (outdegree == indegree), because every time a path enters a middle node, it must also leave it.

- Why Hierholzer's Algorithm works:
  - Choosing the start node: Look for the node with outdegree - indegree == 1. If none exists, the graph is a closed loop (Eulerian Circuit), so any node works as start.
  - Why post-order push (adding to res when adj[cur] is empty):
    - If DFS walks straight to the end node early while side-loops are still unvisited, greedy forward tracking gets stuck.
    - Adding a node to res only after all its outgoing edges are used records the dead-end node first, then unwinds back to finish any side-loops, placing the start node last in res.
  - Reversing res: Reading res backward gives the exact path from start to end, and pairing adjacent nodes ([res[i], res[i - 1]]) forms the final pairs.
"""

from collections import defaultdict, Counter

def validArrangement(pairs):
    adj = defaultdict(list)
    indegree = Counter()
    outdegree = Counter()

    for u, v in pairs:
        adj[u].append(v)
        indegree[v] += 1
        outdegree[u] += 1
        start = u

    for k, outd in outdegree.items():
        if outd - indegree[k] == 1:
            start = k
            break

    stack = [start]
    res = []
    while stack:
        cur = stack[-1]

        if adj[cur]:
            x = adj[cur].pop()
            stack.append(x)
        else:
            res.append(cur)
            stack.pop()

    n = len(res)
    out = []
    for i in range(n - 1, 0, -1):
        out.append([res[i], res[i - 1]])
    return out