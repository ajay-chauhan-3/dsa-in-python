"""
Link: https://leetcode.com/problems/match-substring-after-replacement/

Time Complexity:
- Mapping setup: O(M) (scans M pairs once to build lookup sets).
- Substring matching: O(N * K) (tests up to N starting indices in s, comparing up to K characters of sub with O(1) lookup).
- Overall: O(M + N * K) (where N = len(s), K = len(sub), M = len(mappings)).

Space Complexity:
- Mapping dictionary: O(M) (stores at most M character pairs).
- Overall: O(M).

Concept:
- Main Idea:
  - Try matching sub starting from every index of s one by one.
  - Use a set map to check in O(1) time if a character in sub can change into the needed character in s.

- Why this logic works:
  - Only one change allowed per character:
    - Each character in sub can be changed at most once, so chains like a -> b -> c are not allowed.
    - We only need to check direct pairs from mappings.
  - Why normal KMP fails here:
    - In KMP, a character matches only one fixed character.
    - Here, one character can turn into many different characters, which breaks KMP prefix matching.
    - So checking each starting index directly (and moving to the next start on mismatch) is the safest way.
"""

from collections import defaultdict

def matchReplacement(s, sub, mappings):
    d = defaultdict(set)
    for k, v in mappings:
        d[k].add(v)

    n1 = len(s)
    n2 = len(sub)

    i = j = 0

    while i < n1 and j < n2:
        if s[i] == sub[j] or s[i] in d[sub[j]]:
            i += 1
            j += 1
        else:
            i = i - j + 1
            j = 0

    if j == n2:
        return True
    return False