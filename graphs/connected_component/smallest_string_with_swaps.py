"""
Link: https://leetcode.com/problems/smallest-string-with-swaps/

Time Complexity:
- Graph building: O(N + E) — creates N empty lists and inserts each of the E pairs twice (undirected edges).
- Iterative DFS traversal: O(N + E) — visits each of the N indices once and scans all 2E adjacency entries across all components.
- Sorting components: O(N log N) — if component sizes are k_1, k_2, ..., k_m (where sum of k_i = N), sorting takes sum(k_i log k_i) <= sum(k_i log N) = N log N (worst case: 1 single component of size N takes O(N log N)).
- Placing characters & joining string: O(N) — writes N characters into res and joins them once.
- Overall: O(N + E) + O(N + E) + O(N log N) + O(N) = O(E + N log N) (where N = len(s), E = len(pairs)).

Space Complexity:
- adj list: O(N + E) — stores N lists and 2E edge entries.
- vis, res, stack, idx, char lists: O(N) — each holds at most N elements at any time.
- Overall: O(N + E) + O(N) = O(N + E).

Concept:
- Connected Components (Iterative DFS) + Greedy Sorting: Treat indices as graph nodes and swap pairs as undirected edges; sort indices and characters independently within each connected component.
- Why it works:
  - Transitive swaps: If index a can swap with b, and b can swap with c, then a, b, and c can reach any order among themselves (like bubble sort inside a connected group).
  - Independent groups: Characters cannot move between disconnected components, so each component can be solved separately.
  - Greedy placement: Placing the smallest sorted characters at the smallest sorted indices inside every component produces the lexicographically smallest overall string.
"""

def smallestStringWithSwaps(s,pairs):
    n = len(s)
    adj = [[] for _ in range(n)]

    for u, v in pairs:
        adj[u].append(v)
        adj[v].append(u)

    vis = [0] * n
    res = [''] * n

    def dfs(cur):
        vis[cur] = 1
        stack = [cur]

        char = []
        idx = []

        while stack:
            cur = stack.pop()

            idx.append(cur)
            char.append(s[cur])

            for nxt in adj[cur]:
                if not vis[nxt]:
                    vis[nxt] = 1
                    stack.append(nxt)

        idx.sort()
        char.sort()

        for i, index in enumerate(idx):
            res[index] = char[i]

    for i in range(n):
        if not vis[i]:
            dfs(i)

    return ''.join(res)