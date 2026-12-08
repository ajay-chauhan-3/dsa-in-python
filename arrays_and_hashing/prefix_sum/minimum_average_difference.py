"""
Link: https://leetcode.com/problems/minimum-average-difference/

Time Complexity:
- sum(nums): O(N) — scans all N elements once to get the total sum.
- Single loop: O(N) — checks all N indices once with O(1) math at each step.
- Overall: O(N) + O(N) = O(N) (where N = len(nums)).

Space Complexity:
- Variables only: O(1) — uses only a few integer variables, no extra array.
- Overall: O(1).

Concept:
- Running Prefix & Suffix Sum: Start with total = sum(nums) (right sum) and cur_sum = 0 (left sum).
- At each index i, move nums[i] from right to left (cur_sum += nums[i], total -= nums[i]) and compare their integer averages.
- For the last index (i == n - 1), right side has 0 elements (average = 0), so difference is just cur_sum // (i + 1).
- Use strict > (min_diff > cur_diff) to keep the smallest index on ties.
"""

def minimumAverageDifference(nums):
    n = len(nums)
    total = sum(nums)
    cur_sum = 0

    min_diff = float('inf')
    min_diff_idx = -1

    for i in range(n):
        cur_sum += nums[i]
        total -= nums[i]

        if i == n - 1:  # when i == n - 1 => n - 1 - i = 0
            cur_diff = cur_sum // (i + 1)
        else:
            cur_diff = abs(total // (n - 1 - i) - cur_sum // (i + 1))

        if min_diff > cur_diff:
            min_diff = cur_diff
            min_diff_idx = i

    return min_diff_idx