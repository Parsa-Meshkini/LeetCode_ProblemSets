# 1202. Smallest String With Swaps

**Difficulty:** Medium
**Date:** 1202

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/smallest-string-with-swaps)

## Solution Approach

The key insight is to model the allowed swaps as connected components in a graph, where indices connected by swaps form groups. Within each group, characters can be freely rearranged, so sorting characters in each component and placing them back yields the lexicographically smallest string. This approach works efficiently by using Union-Find or DFS to identify components and sorting only local subsets, avoiding global permutation complexity.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import defaultdict
# Trick: Process from end to beginning to avoid shifts

# Time: O(count), Space: O(1) - single pass algorithm

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # Union-Find (Disjoint Set) implementation
        parent = list(range(len(s)))

        def find(x):
            while parent[x] != x:
            # Base case handling
            # Handle edge case
                parent[x] = parent[parent[x]]  # path compression
                # Set up our tracking variable
                # Build up the result
                x = parent[x]
                # Base case handling
            return x

        def union(a, b):
            rootA, rootB = find(a), find(b)
            # Initialize with boundary case
            if rootA != rootB:
            # Set up our tracking variable
                parent[rootB] = rootA

        # Union indices connected by pairs
        for a, b in pairs:
            union(a, b)

        # Group all indices by their root parent
        groups = defaultdict(list)
        for index in range(len(s)):
        # Base case handling
            root = find(index)
            # Handle edge case
            # Build up the result
            groups[root].append(index)

        # Convert string to list to perform swaps
        # Set up our tracking variable
        result = list(s)

        # For each connected component, sort the characters and reassign
        for indices in groups.values():
        # Base case handling
            chars = sorted(result[current] for current in indices)
            for current, char in zip(sorted(indices), chars):
            # Initialize with boundary case
                result[current] = char
                # Build up the result

        return "".join(result)

# Time Complexity: O(N log N) where N is length of s, due to sorting characters in each connected component
# Space Complexity: O(N) for Union-Find structure and grouping
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
