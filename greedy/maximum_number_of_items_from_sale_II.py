"""
Link: https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/

Time Complexity: O(n log n)
- Counting multiples takes O(n log n): for each f from 1 to n, the inner loop runs n/f times. Total steps = n/1 + n/2 + ... + n/n = n * (1 + 1/2 + ... + 1/n) ≈ n * ln(n) (Harmonic series).
- Sorting deals also takes O(n log n).

Space Complexity: O(n)
- Uses freq, div_count, and deals arrays of size O(n).

Concept:
- Greedily buy the cheapest "2-copy bundle" deals (1 paid + 1 free) whenever a bundle costs less than buying 2 copies of the cheapest item (p < 2 * min_p), then spend leftover budget on the cheapest item.
- Why it works:
  - 1-to-1 pairing rule: Each purchased copy gives at most 1 free copy, and each valid pair (i, j) works at most once. So buying k copies of item i (up to m_i = multiples count) gives k paid + k free = 2k copies at price p each (effective cost p/2 per copy).
  - Greedy sorting: Any deal with p < 2 * min_p beats buying 2 cheapest items (costing 2 * min_p). Sorting by p picks the cheapest 2-copy deals first, and leftover budget buys single copies at min_p.
"""

def maximumSaleItems(items, budget):
    n = len(items)

    # count freq of each factor
    freq = [0] * (n + 1)
    min_p = float('inf')
    for f, p in items:
        freq[f] += 1
        if p < min_p:
            min_p = p

    div_count = [0] * (n + 1)
    for f in range(1, n + 1):
        for multiple in range(f, n + 1, f):
            div_count[f] += freq[multiple]

    # take only those 2-copy costing < 2 * min_p 
    deals = []
    for f, p in items:
        m_i = div_count[f] - 1
        if m_i > 0 and p < 2 * min_p:
            deals.append((p, m_i))

    deals.sort()

    # take low cost 2-copy first
    ans = 0
    for p, factor_count in deals:
        if budget < p:
            break
        take = min(factor_count, budget // p)
        ans += 2 * take
        budget -= take * p

    ans += budget // min_p # take min_cost copy as per leftover budget
    return ans
    