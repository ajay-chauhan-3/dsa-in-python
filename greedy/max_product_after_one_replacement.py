"""
Link: https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

Time Complexity:
- Single pass loop: O(N) (scans N elements once with O(1) comparison and update per step).
- Overall: O(N) (where N = len(nums)).

Space Complexity:
- Variables (max1, max2): O(1) (uses only two integer variables).
- Overall: O(1).

Concept:
- Top Two Absolute Values + Greedy Replacement:
  - Find the two numbers with the largest absolute values (max1, max2) and replace any third number with 100000 (or -100000).

- Why this logic works:
  - Largest magnitude gives largest product:
    - After replacing one element with 100000 (or -100000), the maximum product of 3 numbers is simply abs(a) * abs(b) * 100000.
    - So we only care about the two largest absolute values in the array.
  - Signs never stop us:
    - If max1 and max2 have the same sign (both + or both -), their product is positive, so we replace a third element with +100000.
    - If max1 and max2 have opposite signs (one + and one -), their product is negative, so we replace a third element with -100000 to make the final product positive.
    - Because we have freedom to pick +100000 or -100000, the answer is always max1 * max2 * 100000.
"""

def maxProduct(nums):
    max1 = 0
    max2 = 0

    for x in nums:
        x = abs(x)
        if x >= max1:
            max2 = max1
            max1 = x
        elif x > max2:
            max2 = x

    return max1 * max2 * 100000