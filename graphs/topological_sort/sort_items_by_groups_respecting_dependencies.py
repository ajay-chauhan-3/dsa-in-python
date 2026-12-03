"""
Link: https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/

Time Complexity:
- Assigning unique group IDs: O(N) — scans group list of size N once.
- Graph & indegree setup: O(N + E) — initializes empty lists for at most 2N groups and N items (O(N)), then scans all E dependency edges in beforeItems (O(E)).
- Group topological sort: O(N + E) — at most 2N groups (M + N <= 2N) and at most E inter-group edges.
- Item topological sort: O(N + E) — N items and E item dependency edges.
- Grouping & building final list: O(N) — buckets N items into their groups (O(N)) and extends final_order across all groups (O(N)).
- Overall: O(N) + O(N + E) + O(N + E) + O(N + E) + O(N) = O(N + E) (where N = number of items, E = total dependencies in beforeItems).

Space Complexity:
- group_adj & group_indegree: O(N + E) — at most 2N groups and E edges.
- item_adj & item_indegree: O(N + E) — N items and E edges.
- Topological sort stacks, orders & bucket lists: O(N) — each holds at most 2N elements.
- Overall: O(N + E) + O(N + E) + O(N) = O(N + E).

Concept:
- Two-Level Topological Sort (Kahn's Algorithm): Build two separate dependency graphs—one for groups and one for items—sort both independently, then merge items in group order.
- Why it works:
  - Handling ungrouped items (-1): Giving each -1 item its own unique group ID (starting from m) treats every ungrouped item as an independent 1-item group, keeping the "same group items stay together" rule uniform without breaking ungrouped items.
  - Group-level ordering: Whenever item prev must come before item nxt from a different group, group[prev] must come before group[nxt]. Topological sort on group_adj places whole groups in valid order (or detects a group-level cycle).
  - Item-level ordering: Topological sort on item_adj orders all items globally (or detects an item-level cycle).
  - Combining both orders: Iterating through item_order puts items of each group in valid relative order, and collecting buckets in group_order keeps group members adjacent while satisfying all cross-group dependencies.
"""


def sortItems(n, m, group, beforeItems):
    group_id = m  # existing groups are 0 to m-1, so new groups for -1 start from m

    for i in range(len(group)):
        if group[i] == -1:
            group[i] = group_id
            group_id += 1

    group_adj = [[] for _ in range(group_id)]
    group_indegree = [0] * group_id

    item_adj = [[] for _ in range(n)]
    item_indegree = [0] * n

    for nxt in range(n):
        for prev in beforeItems[nxt]:
            item_adj[prev].append(nxt)
            item_indegree[nxt] += 1

            if group[prev] != group[nxt]:
                group_adj[group[prev]].append(group[nxt])
                group_indegree[group[nxt]] += 1

    def topological_sort(adj, indegree):
        total_nodes = len(adj)
        stack = [i for i in range(total_nodes) if indegree[i] == 0]
        order = []

        while stack:
            cur = stack.pop()
            order.append(cur)

            for nxt in adj[cur]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    stack.append(nxt)

        return order if len(order) == total_nodes else []

    group_order = topological_sort(group_adj, group_indegree)
    if not group_order:
        return []

    item_order = topological_sort(item_adj, item_indegree)
    if not item_order:
        return []

    map_item_order_to_group = [[] for _ in range(group_id)]
    for item_id in item_order:
        map_item_order_to_group[group[item_id]].append(item_id)

    final_order = []
    for group_no in group_order:
        final_order.extend(map_item_order_to_group[group_no])

    return final_order