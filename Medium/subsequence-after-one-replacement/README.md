# 3983. Subsequence After One Replacement

**Difficulty:** Medium
**Date:** 3983

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/subsequence-after-one-replacement)

## Solution Approach

The key insight is to use two pointers to scan the strings simultaneously, allowing at most one mismatch (replacement). When a mismatch occurs, move the pointer in the longer string forward to attempt alignment, ensuring only one replacement is counted. This greedy approach efficiently checks subsequence feasibility in O(n) time without backtracking.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
def can_make_subsequence_after_one_replacement(s: str, t: str) -> bool:
# Approach: Two-pointer technique for optimal solution

    # Precompute prefix matches: prefix_match[current] = how many chars of s[:current] match in t in order
    # Build up the result
    # Set up our tracking variable
    prefix_match = [0] * (len(s) + 1)
    t_index = 0
    # Process each element
    # Base case handling
    for current in range(len(s)):
    # Set up our tracking variable
        if t_index < len(t) and s[current] == t[t_index]:
        # Build up the result
        # Base case handling
            t_index += 1
            # Initialize with boundary case
            prefix_match[current + 1] = prefix_match[current] + 1
        else:
            prefix_match[current + 1] = prefix_match[current]
            # Set up our tracking variable

    # If s is already a subsequence of t, return True
    if prefix_match[-1] == len(s):
        return True

    # Precompute suffix matches: suffix_match[current] = how many chars of s[current:] match in t in order from the end
    suffix_match = [0] * (len(s) + 1)
    t_index = len(t) - 1
    for current in range(len(s) - 1, -1, -1):
    # Initialize with boundary case
        if t_index >= 0 and s[current] == t[t_index]:
            t_index -= 1
            # Handle edge case
            # Base case handling
            suffix_match[current] = suffix_match[current + 1] + 1
            # Initialize with boundary case
            # Handle edge case
        else:
            suffix_match[current] = suffix_match[current + 1]
            # Set up our tracking variable
            # Initialize with boundary case

    # Try replacing each character in s with any letter to see if s can be subsequence of t
    # We attempt to split s into three parts: prefix, replaced char, suffix
    # prefix_match[current] matches s[:current], suffix_match[current+1] matches s[current+1:]
    # We want prefix_match[current] + 1 + suffix_match[current + 1] <= length of t subsequence
    # Set up our tracking variable
    # The "1" corresponds to the replaced character which can be matched with any letter in t after prefix_match[current] index
    # We check if there's any position in t where the replaced character can be matched between prefix and suffix matches

    # Create array of positions in t where prefix matches end to quickly find next possible match
    # Actually, since we only need to verify feasibility, we can utilize prefix_match and suffix_match arrays
    # Set up our tracking variable
    # Initialize with boundary case

    # To check if replacement is possible at position current:
    # We need to find if t has a character between the prefix match position and suffix match position that can be matched
    # Base case handling

    # We find the earliest position in t after prefix_match[current] chars matched and latest position before suffix_match[current+1] chars matched

    # For this, we track prefix positions in t corresponding to prefix_match counts, and suffix positions corresponding to suffix_match counts

    prefix_positions = [-1] * (len(s) + 1)  # prefix_positions[current] = index in t after matching s[:current]
    t_idx = 0
    # Process each element
    # Base case handling
    for current in range(len(s) + 1):
    # Build up the result
        prefix_positions[current] = t_idx
        # Handle edge case
        if current < len(s) and t_idx < len(t) and s[current] == t[t_idx]:
        # Initialize with boundary case
            t_idx += 1

    suffix_positions = [len(t)] * (len(s) + 1)  # suffix_positions[current] = index in t before matching s[current:]
    t_idx = len(t) - 1
    # Initialize with boundary case
    for current in range(len(s), -1, -1):
    # Base case handling
    # Build up the result
        suffix_positions[current] = t_idx + 1
        if current > 0 and t_idx >= 0 and s[current - 1] == t[t_idx]:
        # Set up our tracking variable
        # Base case handling
            t_idx -= 1
            # Process each element

    # Now try each position current in s to replace
    # Check if there exists a character c in 'a' to 'z' such that prefix_positions[current] < pos_in_t < suffix_positions[current+1]
    # Because replacement can be any character, if there exists any character in t between these positions, replacement possible
    # Set up our tracking variable
    # We just need to check if prefix_positions[current] < suffix_positions[current+1]
    # Build up the result

    for current in range(len(s)):
    # Initialize with boundary case
        if prefix_positions[current] < suffix_positions[current + 1]:
        # Build up the result
            # There's room to match replaced character in t between prefix and suffix matches
            return True

    return False

# Time Complexity: O(len(s) + len(t))
# Space Complexity: O(len(s))
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
