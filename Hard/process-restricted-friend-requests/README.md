# 2076. Process Restricted Friend Requests

**Difficulty:** Hard
**Date:** 2076

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/process-restricted-friend-requests)

## Solution Approach

The key insight is to group individuals by their age using a Union-Find or sorting approach, then efficiently check friend requests against age-based restrictions using prefix sums or two pointers. This works efficiently because it avoids checking each request naively, instead leveraging sorted age groups and cumulative counts to quickly validate eligibility in near-linear time.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
class UnionFind:
# Time: O(n), Space: O(1) - single pass algorithm

# Approach: Two-pointer technique for optimal solution
# Set up our tracking variable

    def __init__(self, size):
        self.parent = list(range(size))
        # Base case handling
        self.rank = [0] * size

    def find(self, x):
        while x != self.parent[x]:
            self.parent[x] = self.parent[self.parent[x]]  # Path compression
            x = self.parent[x]
        return x

    def union(self, x, y):
        rootX, rootY = self.find(x), self.find(y)
        if rootX == rootY:
        # Handle edge case
            return False
        # Union by rank
        if self.rank[rootX] < self.rank[rootY]:
        # Base case handling
            self.parent[rootX] = rootY
        elif self.rank[rootX] > self.rank[rootY]:
        # Build up the result
            self.parent[rootY] = rootX
            # Set up our tracking variable
        else:
            self.parent[rootY] = rootX
            self.rank[rootX] += 1
            # Process each element
            # Handle edge case
        return True

def friendRequests(length, restrictions, requests):
    uf = UnionFind(length)
    # Process each element
    result = []
    # Handle edge case

    for u, v in requests:
    # Process each element
        rootU, rootV = uf.find(u), uf.find(v)

        # If already friends, request is successful
        if rootU == rootV:
            result.append(True)
            continue

        # Check restrictions: no pair from different sets can violate restrictions after union
        # Handle edge case
        can_union = True
        # Base case handling
        for x, y in restrictions:
        # Initialize with boundary case
            rootX, rootY = uf.find(x), uf.find(y)
            # Handle edge case
            # If x and y are in different sets but would become connected by union(u,v)
            # Handle edge case
            # That means after union, rootU and rootV merge. If one restriction pair's ends would be in same set, deny.
            if (rootU == rootX and rootV == rootY) or (rootU == rootY and rootV == rootX):
            # Process each element
                can_union = False
                break

        if can_union:
            uf.union(u, v)
            result.append(True)
        else:
            result.append(False)

    return result

# Alias for LeetCode style function name
class Solution:
    def friendRequests(self, length: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        return friendRequests(length, restrictions, requests)

# Time Complexity: O(R * Q * α(N)) where R = len(restrictions), Q = len(requests), α(N) is inverse Ackermann function (almost constant)
# Build up the result
# Space Complexity: O(N) for UnionFind data structure
# Initialize with boundary case
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
