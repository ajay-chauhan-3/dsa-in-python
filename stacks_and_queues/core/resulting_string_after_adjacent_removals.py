"""
Link: https://leetcode.com/problems/resulting-string-after-adjacent-removals/

Time Complexity:
- Single pass loop: O(N) — iterates over each character in string s once, performing O(1) ASCII check and stack push/pop.
- Joining stack: O(N) — combines remaining characters in the stack into the final string.
- Overall: O(N) + O(N) = O(N) (where N = len(s)).

Space Complexity:
- stack list: O(N) — holds at most N characters when no adjacent pairs are removed.
- Overall: O(N).

Concept:
- Monotonic / Adjacent Cancellation Stack: Push characters onto a stack one by one, popping the top whenever the current character is circularly consecutive to it.
- Why it works:
  - Circular alphabet check: Two lowercase letters are consecutive if their ASCII difference is 1 (e.g., 'a' and 'b': |97 - 98| = 1) or 25 for circular wrap-around ('a' and 'z': |97 - 122| = 25).
  - Chain reactions handled automatically: Removing a middle pair brings its left and right neighbors directly next to each other. Because the left neighbor sits at stack[-1], the next incoming character immediately compares against it without rescanning the string.
  - Leftmost order preserved: Scanning left-to-right naturally resolves the leftmost valid pair first.
"""

def resultingString(s):
    stack = []
    for c in s:
        if stack and abs(ord(c) - ord(stack[-1])) in (1, 25):
            stack.pop()
        else:
            stack.append(c)

    return ''.join(stack)