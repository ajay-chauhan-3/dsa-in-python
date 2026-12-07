"""
Link: https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/

Time Complexity:
- Solution 1 (Top-Down DP):
  - DP table creation: O(N) — creates an N x 3 grid (3 * N cells).
  - Memoized DFS calls: O(N) — solves N * 3 = 3N unique states (i, p), each in O(1) time.
  - Overall: O(N) + O(N) = O(N) (where N = len(ham)).

- Solution 2 (Bottom-Up DP):
  - DP table creation: O(N) — creates an (N + 1) x 3 grid.
  - Nested loops: O(N) — outer loop runs N times (from N - 1 down to 0) and inner loop runs 3 times per index, doing O(1) work per step (3 * N operations).
  - Overall: O(N) + O(N) = O(N).

- Solution 3 (Space-Optimized DP):
  - Single backward loop: O(N) — scans N indices once from N - 1 down to 0, doing O(1) operations per index.
  - Overall: O(N).

Space Complexity:
- Solution 1 (Top-Down DP):
  - dp table: O(N) — stores 3 * N integer states.
  - Recursion call stack: O(N) — goes at most N calls deep from index 0 to N.
  - Overall: O(N) + O(N) = O(N).

- Solution 2 (Bottom-Up DP):
  - dp table: O(N) — stores 3 * (N + 1) integer states (no recursion stack).
  - Overall: O(N).

- Solution 3 (Space-Optimized DP):
  - State variables: O(1) — uses only 6 integer variables (next_hungry, next_full_or_empty, next_have_bucket, cur_hungry, cur_full_or_empty, cur_have_bucket).
  - Overall: O(1).

Concept:
- 2D Dynamic Programming (State: (i, p)): At each index i, decide whether to place a bucket or not while tracking the status p (3 possible values: 0, 1, 2) of the immediately previous index (i - 1).

- How to think about this (Core Intuition):
  - A hamster at index i only cares about two neighbors: left (i - 1) and right (i + 1).
  - When we stand at index i moving left-to-right, we already decided what to put at index i - 1, and we are about to decide index i (which affects index i + 1).
  - So at any index i, we only need 1 piece of information from index i - 1, represented by state variable p (3 possible values):
    - p = 0 (Safe / Neutral): Index i - 1 is either an empty dot '.' with NO bucket, OR a hamster 'H' that is already fed. Nothing at i - 1 needs help from index i.
    - p = 1 (Bucket at Left): Index i - 1 has a food bucket. If index i has a hamster 'H', it gets fed immediately for free!
    - p = 2 (Hungry Hamster at Left): Index i - 1 has an unfed hamster 'H'. Index i MUST be a food bucket to save it, otherwise that hamster starves forever.

- Why the transitions work:
  1. When ham[i] == 'H' (Current cell is a Hamster):
     - If p == 2 (previous cell was ALSO an unfed hamster): Impossible! Two unfed hamsters sit side-by-side with no space for a bucket between them -> return inf.
     - If p == 1 (previous cell has a bucket): Current hamster eats from the left bucket, so it is full -> move to i + 1 with p = 0 (safe).
     - If p == 0 (previous cell has no bucket): Current hamster is still hungry and depends on index i + 1 to feed it -> move to i + 1 with p = 2 (hungry).
  2. When ham[i] == '.' (Current cell is Empty):
     - Choice 1 (Place a bucket — take): Costs +1 bucket, and now index i has a bucket -> move to i + 1 with p = 1. (Valid for all p, and mandatory if p == 2).
     - Choice 2 (Leave it empty — skip): Costs 0 buckets, and index i has no bucket -> move to i + 1 with p = 0. (Allowed ONLY if p != 2; if p == 2, skipping leaves the previous hamster unfed -> inf).
  3. Base Case (i == n):
     - If p == 2: The last hamster at index n - 1 is still hungry with no index n to feed it -> return inf.
     - Otherwise (p == 0 or p == 1): All hamsters are fed -> return 0.
"""


# Solution 1: Top-Down DP (Memoization)
# ham is a string
def minimumBuckets(ham):
    n = len(ham)
    dp = [[-1] * 3 for _ in range(n)]

    def dfs(i, p):
        if i == n:
            return float('inf') if p == 2 else 0

        if dp[i][p] != -1:
            return dp[i][p]

        # p = 0 : no bucket (.) or filled stomach H
        # p = 1 : bucket at previous index
        # p = 2 : empty stomach H at previous index
        res = float('inf')
        if ham[i] == 'H':
            if p == 2:
                res = float('inf')
            if p == 1:
                res = dfs(i + 1, 0)
            if p == 0:
                res = dfs(i + 1, 2)
        else:
            take = 1 + dfs(i + 1, 1)
            if p == 2:
                skip = float('inf')
            else:
                skip = dfs(i + 1, 0)
            res = min(take, skip)

        dp[i][p] = res
        return res

    res = dfs(0, 0)
    return -1 if res == float('inf') else res


# Solution 2: Bottom-Up DP (Tabulation)

def minimumBuckets(ham):
    n = len(ham)
    dp = [[0] * 3 for _ in range(n + 1)]
    dp[n][2] = float('inf')

    for i in range(n - 1, -1, -1):
        for p in range(3):
            res = float('inf')
            if ham[i] == 'H':
                if p == 2:
                    res = float('inf')
                if p == 1:
                    res = dp[i + 1][0]
                if p == 0:
                    res = dp[i + 1][2]
            else:
                take = 1 + dp[i + 1][1]
                if p == 2:
                    skip = float('inf')
                else:
                    skip = dp[i + 1][0]
                res = min(take, skip)
            dp[i][p] = res

    return -1 if dp[0][0] == float('inf') else dp[0][0]


# Solution 3: Space-Optimized DP (O(1) Space)

def minimumBuckets(ham):
    n = len(ham)

    next_hungry = float('inf')  # state p = 2
    next_full_or_empty = 0      # state p = 0
    next_have_bucket = 0        # state p = 1

    for i in range(n - 1, -1, -1):
        if ham[i] == 'H':
            cur_hungry = float('inf')
            cur_have_bucket = next_full_or_empty
            cur_full_or_empty = next_hungry
        else:
            cur_have_bucket = min(1 + next_have_bucket, next_full_or_empty)
            cur_full_or_empty = min(1 + next_have_bucket, next_full_or_empty)
            cur_hungry = 1 + next_have_bucket

        next_hungry, next_full_or_empty, next_have_bucket = (
            cur_hungry,
            cur_full_or_empty,
            cur_have_bucket,
        )

    return -1 if next_full_or_empty == float('inf') else next_full_or_empty