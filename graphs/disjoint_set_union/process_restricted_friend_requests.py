"""
Link: https://leetcode.com/problems/process-restricted-friend-requests/

Time Complexity: O(N + Q * R * α(N))
- Initializing parent and rank arrays takes O(N). For each of the Q requests, we check all R restrictions using DSU find/union.
- Why α(N): Without optimizations, DSU takes O(N). Union by rank cuts height to O(log N), and adding path compression flattens the tree further to O(α(N)) (inverse Ackermann, ≤ 4, practically O(1)).

Space Complexity: O(N)
- Uses parent and rank arrays of size N (plus O(N) recursion stack in find, excluding output array of size Q).

Concept:
- Use Disjoint Set Union (DSU) to group friends into connected components and check before merging if any restricted pair would end up in the same group.
- Why it works:
  - Merging two groups (u_par, v_par) connects everyone in u's group with everyone in v's group.
  - A request fails only if some restricted pair (x, y) has one person in u's group and the other in v's group.
  - Checking roots of all restrictions before calling union ensures no indirect friendship breaks any rule.
"""


def friendRequests(n, restrictions, requests):

    parent = [i for i in range(n)]
    rank = [0]*n

    def find(u):
        if u == parent[u]:
            return u
        parent[u] = find(parent[u])    
        return parent[u]

    def union(u,v):
        u_par = find(u)
        v_par = find(v)

        if u_par == v_par:
            return 

        if rank[u_par]>rank[v_par]:
            parent[v_par] = u_par
        elif rank[u_par]<rank[v_par]:
            parent[u_par] = v_par
        else:
            rank[u_par]+=1
            parent[v_par] = u_par

    res = []

    for u,v in requests:
        u_par = find(u)
        v_par = find(v)

        can_friends = True

        if u_par != v_par:
            for x_enemy,y_enemy in restrictions:
                x_par = find(x_enemy)
                y_par = find(y_enemy)

                if (x_par == u_par and y_par == v_par) or (x_par == v_par and y_par == u_par):
                    can_friends = False
                    break
        
        if can_friends:
            union(u,v)

        res.append(can_friends)

    return res



        