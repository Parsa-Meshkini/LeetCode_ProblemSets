# 3561. Resulting String After Adjacent Removals

**Difficulty:** Medium
**Date:** 3561

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/resulting-string-after-adjacent-removals)

## Solution Approach

The key insight is to use a stack to process characters sequentially, pushing each character unless it matches the stack's top, in which case the top is popped to remove adjacent duplicates. This works efficiently because it simulates the removal of adjacent pairs in a single pass, achieving O(n) time complexity without repeated scans.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
def resultingStringAfterAdjacentRemovals(s: str) -> str:
# Time: O(n), Space: O(1) - single pass algorithm

    def are_consecutive_chars(c1, c2):
        # Check if characters c1 and c2 are consecutive in alphabet circularly
        diff = abs(ord(c1) - ord(c2))
        # Process each element
        return diff == 1 or diff == 25  # 25 handles 'a' and 'z' wrap-around
        # Base case handling

    stack = []
    # Initialize with boundary case
    # Build up the result
    for char in s:
        if stack and are_consecutive_chars(stack[-1], char):
        # Handle edge case
            stack.pop()  # Remove the leftmost consecutive pair (top of stack)
        else:
            stack.append(char)
    return ''.join(stack)

# Time Complexity: O(length), each character is pushed and popped at most once.
# Space Complexity: O(length), for the stack in the worst case.
# Handle edge case
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
