"""
Link: https://leetcode.com/problems/ugly-number-iii/

Time Complexity:
- LCM setup: O(log(max(a, b, c))) — each pairwise gcd(x, y) takes O(log(min(x, y))), and across pairs (a,b), (a,c), (b,c), the larger pair can be up to max(a, b, c).
- Binary search loop: O(log(MAX_VAL)) — searches from 1 to 2 * 10^9 (~31 steps), running ugly_num_count(mid) in O(1) per step.
- Overall: O(log(max(a, b, c)) + log(2 * 10^9)) = O(log(MAX_VAL)) (~31 steps in practice).

Space Complexity:
- LCM variables & search pointers: O(1) — uses only a few integer variables (lcm_ab, lcm_ac, lcm_bc, lcm_abc, low, high).
- Overall: O(1).

Concept:
- Use Binary Search on Answer + Inclusion-Exclusion Principle to find the smallest number x that has at least n multiples of a, b, or c up to x.
- Why it works:
  - Monotonic count (Binary Search): 
    - As x grows, the count of ugly numbers <= x never decreases (monotonic). 
    - binary search for the first x where count(x) >= n, which is guaranteed to be the nth ugly number itself (because at the exact nth ugly number, count jumps from n - 1 to n).

  - Inclusion-Exclusion Principle: 
    - Numbers divisible by a up to x = floor(x / a). 
    - Simply adding floor(x/a) + floor(x/b) + floor(x/c) double-counts common multiples (multiples of lcm(a,b), lcm(b,c), lcm(a,c)), so we subtract them. 
    - Subtracting all three pairs removes numbers divisible by all three (lcm(a,b,c)) completely, so we add floor(x / lcm(a,b,c)) back once:

    |A ∪ B ∪ C| = |A| + |B| + |C| - |A ∩ B| - |A ∩ C| - |B ∩ C| + |A ∩ B ∩ C|

    count(x) = x//a + x//b + x//c - x//lcm(a,b) - x//lcm(a,c) - x//lcm(b,c) + x//lcm(a,b,c)
"""

import math
def nthUglyNumber(n,a,b,c):
    lcm_ab = math.lcm(a, b)
    lcm_ac = math.lcm(a, c)
    lcm_bc = math.lcm(b, c)
    lcm_abc = math.lcm(lcm_ab, c)

    def ugly_num_count(num):
        return num//a + num//b + num//c - num//lcm_ab - num//lcm_ac - num//lcm_bc + num//lcm_abc

    low = 1
    last = 2 * (10**9)
    high = last + 1

    while low < high:
        mid = (low + high) // 2

        if ugly_num_count(mid) < n:
            low = mid + 1
        else:
            high = mid

    if low == last + 1:
        return -1

    return low