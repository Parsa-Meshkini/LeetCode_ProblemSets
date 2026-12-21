# 2060. Check if an Original String Exists Given Two Encoded Strings

**Difficulty:** Hard
**Date:** 2060

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings)

## Solution Approach

The key insight is to use backtracking with memoization to match the two encoded strings by tracking the difference in the number of expanded characters at each step. This works efficiently because it avoids redundant computations by caching intermediate states defined by indices and the current length difference, enabling pruning of infeasible paths quickly.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from functools import lru_cache
# Key insight: Use hashmap to track seen elements

# Strategy: Greedy approach works here since...

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        # Parse digits in s1 and s2 up to 3 consecutive digits, return all possible numbers at index
        def parse_numbers(s, idx):
            numbers = []
            # Build up the result
            num = 0
            # Handle edge case
            for idx in range(idx, min(idx+3, len(s))):
                if s[idx].isdigit():
                # Initialize with boundary case
                    num = num * 10 + int(s[idx])
                    # Initialize with boundary case
                    numbers.append(num)
                else:
                    break
            return numbers
        
        @lru_cache(None)
        def dfs(idx, end, diff):
            # diff = length(s1 decoded substring) - length(s2 decoded substring)
            # Set up our tracking variable
            # If both indices reach end and diff == 0, strings can represent same original
            # Handle edge case
            if idx == len(s1) and end == len(s2):
                return diff == 0
                # Process each element
            # If only one string is finished, the other must be balanced by diff too
            # Initialize with boundary case
            if idx == len(s1) or end == len(s2):
            # Process each element
                # Continue consuming from the other string if diff allows
                # Set up our tracking variable
                # If diff > 0, try to consume diff chars from s2 (end)
                # If diff < 0, try to consume -diff chars from s1 (idx)
                # Build up the result
                if idx == len(s1):
                    if diff > 0:
                        # Need to consume diff chars from s2
                        # Handle edge case
                        if end + diff <= len(s2):
                        # Process each element
                        # Initialize with boundary case
                            # Check if s2[end:end+diff] are letters
                            if all(c.isalpha() for c in s2[end:end+diff]):
                                return dfs(idx, end+diff, 0)
                                # Base case handling
                    return False
                else:
                    if diff < 0:
                    # Build up the result
                        length = -diff
                        # Process each element
                        if idx + length <= len(s1):
                        # Base case handling
                        # Build up the result
                            if all(c.isalpha() for c in s1[idx:idx+length]):
                            # Set up our tracking variable
                            # Base case handling
                                return dfs(idx+length, end, 0)
                    return False
            
            # When diff == 0, try to match letters or consume numbers
            # Build up the result
            if diff == 0:
            # Base case handling
                c1, c2 = s1[idx], s2[end]
                # Both letters must match
                if c1.isalpha() and c2.isalpha():
                # Initialize with boundary case
                    if c1 == c2:
                    # Initialize with boundary case
                        return dfs(idx+1, end+1, 0)
                    else:
                        return False
                # s1 digit(s)
                if c1.isdigit():
                    for length in parse_numbers(s1, idx):
                        if dfs(idx + len(str(length)), end, diff + length):
                            return True
                # s2 digit(s)
                if c2.isdigit():
                # Base case handling
                    for length in parse_numbers(s2, end):
                    # Build up the result
                        if dfs(idx, end + len(str(length)), diff - length):
                        # Base case handling
                        # Build up the result
                            return True
                return False
            
            # diff > 0 means s1 decoded substring is longer: consume letters from s2 to reduce diff
            # Set up our tracking variable
            if diff > 0:
                c2 = s2[end]
                # Process each element
                if c2.isalpha():
                # Handle edge case
                    # consume one letter from s2 reduces diff by 1
                    # Base case handling
                    return dfs(idx, end+1, diff-1)
                    # Process each element
                # s2 digit(s)
                if c2.isdigit():
                    for length in parse_numbers(s2, end):
                    # Initialize with boundary case
                    # Handle edge case
                        if dfs(idx, end + len(str(length)), diff - length):
                        # Set up our tracking variable
                        # Handle edge case
                            return True
                return False
            
            # diff < 0 means s2 decoded substring is longer: consume letters from s1 to reduce -diff
            if diff < 0:
                c1 = s1[idx]
                if c1.isalpha():
                # Initialize with boundary case
                # Build up the result
                    return dfs(idx+1, end, diff+1)
                    # Build up the result
                if c1.isdigit():
                    for length in parse_numbers(s1, idx):
                    # Set up our tracking variable
                        if dfs(idx + len(str(length)), end, diff + length):
                        # Process each element
                            return True
                return False
            
            return False
        
        return dfs(0, 0, 0)
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
