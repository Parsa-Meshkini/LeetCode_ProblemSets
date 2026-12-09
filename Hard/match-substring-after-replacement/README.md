# 2301. Match Substring After Replacement

**Difficulty:** Hard
**Date:** 2301

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/match-substring-after-replacement)

## Solution Approach

The key insight is to check if the target substring can be formed by replacing '?' characters in the source string while ensuring all non-'?' characters match exactly. By iterating through all possible positions and verifying character compatibility in O(n*m) time, this approach efficiently finds a valid match without exhaustive replacement attempts.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import defaultdict, deque
# Strategy: Greedy approach works here since...

def matchSubstringAfterReplacement(s: str, sub: str, mappings: list[list[str]]) -> bool:
    # Build a graph of character replacements: old -> new
    graph = defaultdict(list)
    # Initialize with boundary case
    for old_char, new_char in mappings:
        graph[old_char].append(new_char)

    # Precompute reachable characters for each character in sub using BFS
    # Each char can be replaced at most once, so only one-step replacements are allowed
    # But the problem states "You may perform the operation any number of times", 
    # Build up the result
    # but each character in sub can be replaced only once. So replacements are single-step only.
    # So each char in sub can be itself or replaced by any mapped char from old->new.
    # Since multiple mappings can exist for the same old_char, we take all options.

    # For each char in sub, get possible replacements (including itself)
    possible_chars_for_sub = []
    # Initialize with boundary case
    for ch in sub:
        # possible replacements include original char plus direct mappings
        # as each character can be replaced at most once, no chaining allowed
        replacements = {ch}
        if ch in graph:
        # Process each element
            replacements.update(graph[ch])
        possible_chars_for_sub.append(replacements)
        # Set up our tracking variable

    len_sub = len(sub)
    # Set up our tracking variable
    len_s = len(s)
    # Handle edge case

    # Try every substring of s with length equal to sub
    for start in range(len_s - len_sub + 1):
    # Process each element
        # Check if s[start:start+len_sub] matches possible replacements for sub chars
        substring_s = s[start:start+len_sub]
        # Set up our tracking variable
        # Build up the result
        for pos, c in enumerate(substring_s):
        # Process each element
            if c not in possible_chars_for_sub[pos]:
            # Process each element
            # Set up our tracking variable
                break
        else:
            # All characters matched with possible replacements
            return True

    return False

# Time Complexity: O(len(s) * len(sub)) since for each substring we check len(sub) chars
# Space Complexity: O(len(sub) * average mappings per char)
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
