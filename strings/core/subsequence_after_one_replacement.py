"""
Link: https://leetcode.com/problems/subsequence-after-one-replacement/

Time Complexity:
- Left-to-right greedy pass: O(M) (scans t once to find earliest matches for s).
- Right-to-left greedy pass: O(M) (scans t backward once to find latest matches for s).
- Split check loop: O(N) (tests each of the N indices in s as the single changed character).
- Overall: O(N + M) (where N = len(s), M = len(t)).

Space Complexity:
- left array: O(N) stores earliest match index in t for each prefix of s.
- right array: O(N) stores latest match index in t for each suffix of s.
- Overall: O(N) + O(N) = O(N)

Concept:
- Prefix and Suffix Greedy Matching:
  - Precompute the earliest match index in t from the left (left[]) and latest match index from the right (right[]) for every character of s.
  - Try changing one index i of s and check if a free character exists in t between the left prefix match (L) and right suffix match (R).

- Why this logic works:
  - Greedy matching leaves maximum room:
    - Matching s[0..i-1] as early as possible in t (L = left[i-1]) and s[i+1..n1-1] as late as possible in t (R = right[i+1]) maximizes the gap between them.
  - Why R - L >= 2 means success:
    - For s[i] to match after changing it to any letter, there must be at least one unused index in t strictly between index L and index R.
    - Indices strictly between L and R exist only when R - L >= 2 (at least one slot like L + 1 is available).
  - Edge boundaries:
    - If i == 0, there is no left part needed, so L = -1.
    - If i == n1 - 1, there is no right part needed, so R = len(t).
"""

def canMakeSubsequence(s, t):
    n1, n2 = len(s), len(t)
    if n1 > n2:
        return False

    # left[i] = earliest index of t where s[0..i] match
    left = [n2] * n1
    i = j = 0
    while i < n1 and j < n2:
        if s[i] == t[j]:
            left[i] = j
            i += 1
        j += 1

    if i == n1:
        return True

    # right[i] = latest index of t where s[i..n1-1] match
    right = [-1] * n1
    i, j = n1 - 1, n2 - 1
    while i >= 0 and j >= 0:
        if s[i] == t[j]:
            right[i] = j
            i -= 1
        j -= 1

    for i in range(n1):
        L = -1 if i == 0 else left[i - 1]
        R = n2 if i == n1 - 1 else right[i + 1]

        if L != n2 and R != -1 and R - L >= 2:
            return True

    return False