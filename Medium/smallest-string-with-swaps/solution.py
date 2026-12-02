"""
1202. Smallest String With Swaps
Difficulty: Medium

Approach: [Your approach here]
"""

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


if __name__ == "__main__":
    # Test cases
    pass
