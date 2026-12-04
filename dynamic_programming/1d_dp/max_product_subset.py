"""
Link: https://www.geeksforgeeks.org/problems/maximum-product-subset-of-an-array/1

Time Complexity:
- DFS with memoization: O(N) — solves each index from 0 to N - 1 once, doing O(1) multiplication and min/max checks per state.
- Overall: O(N).

Space Complexity:
- dp list: O(N) — stores (min_product, max_product) tuple for N indices.
- Recursion stack: O(N) — goes N calls deep from index 0 to N - 1.
- Overall: O(N) + O(N) = O(N).

Concept:
- Dynamic Programming (Track Both Min and Max Products): At every index, track both the minimum and maximum subset products possible from that index to the end.
- Why it works:
  - Sign flip with negative numbers: Multiplying a negative number (arr[i] < 0) with the smallest negative product (last_min) flips the sign and produces the largest positive product.
  - Five choices at each step: For each element arr[i], the new min/max subset product comes from:
    1. Multiplying arr[i] with previous min (last_min * arr[i])
    2. Multiplying arr[i] with previous max (last_max * arr[i])
    3. Skipping arr[i] and keeping previous min (last_min)
    4. Skipping arr[i] and keeping previous max (last_max)
    5. Starting a fresh single-element subset with arr[i] alone (handles zeros or negative prefixes).
"""

# Solution 1: Top-Down DP (DFS + Memoization)

def findMaxProduct(arr):
    mod = 10**9 + 7
    n = len(arr)
    dp = [None] * n

    def dfs(i):
        if i == n - 1:
            return arr[i], arr[i]

        if dp[i] != None:
            return dp[i]

        last_min, last_max = dfs(i + 1)

        take1 = last_min * arr[i]
        take2 = last_max * arr[i]

        dp[i] = (
            min(take1, take2, last_min, last_max, arr[i]),
            max(take1, take2, last_min, last_max, arr[i]),
        )
        return dp[i]

    last_min, last_max = dfs(0)
    return last_max % mod if last_max >= 0 else last_max


# Solution 2: Space-Optimized Bottom-Up DP
# Time Complexity:
# - Single backward loop: O(N) — scans N - 1 elements once, doing O(1) arithmetic and min/max comparisons per step.
# - Overall: O(N).
# Space Complexity:
# - Tracking variables (last_min, last_max, min_prod, max_prod): O(1) — uses only constant extra integer variables.
# - Overall: O(1).

def findMaxProduct(arr):
    mod = 10**9 + 7
    n = len(arr)

    last_min, last_max = arr[-1], arr[-1]

    for i in range(n - 2, -1, -1):
        min_prod = last_min * arr[i]
        max_prod = last_max * arr[i]

        last_min,last_max = min(min_prod, max_prod, last_min, last_max, arr[i]),max(min_prod, max_prod, last_min, last_max, arr[i])

    return last_max % mod if last_max >= 0 else last_max