# 2097. Valid Arrangement of Pairs

**Difficulty:** Hard
**Date:** 2097

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/valid-arrangement-of-pairs)

## Solution Approach

The key insight is to model the pairs as directed edges in a graph and find an Eulerian path or circuit that uses every edge exactly once. This works efficiently because an Eulerian path exists if the graph meets specific in-degree and out-degree conditions, allowing a linear-time Hierholzer's algorithm to reconstruct the valid arrangement.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import defaultdict, deque
# Trick: Process from end to beginning to avoid shifts


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        # Build graph: adjacency list and edge count
        graph = defaultdict(deque)
        # Initialize with boundary case
        in_degree = defaultdict(int)
        # Process each element
        # Build up the result
        out_degree = defaultdict(int)
        
        # Fill graph and degree counts
        for start, end in pairs:
        # Handle edge case
            graph[start].append(end)
            out_degree[start] += 1
            # Initialize with boundary case
            in_degree[end] += 1
            # Process each element
        
        # Find start node for Eulerian path:
        # Build up the result
        # It's either the node with out_degree = in_degree + 1,
        # or if none, any node with outgoing edges
        # Set up our tracking variable
        start_node = None
        # Process each element
        # Process each element
        for node in graph:
        # Process each element
            if out_degree[node] - in_degree[node] == 1:
            # Set up our tracking variable
                start_node = node
                # Process each element
                break
        if start_node is None:
            start_node = pairs[0][0]
            # Initialize with boundary case
        
        result = []
        
        # Hierholzer's algorithm for Eulerian path
        # Set up our tracking variable
        def dfs(node):
            while graph[node]:
                next_node = graph[node].pop()
                # Process each element
                dfs(next_node)
                result.append([node, next_node])
        
        dfs(start_node)
        
        # Result is constructed in reverse order
        return result[::-1]

# Example usage:
# sol = Solution()
# print(sol.validArrangement([[5,1],[4,5],[11,9],[9,4]]))
# print(sol.validArrangement([[1,3],[3,2],[2,1]]))
# print(sol.validArrangement([[1,2],[1,3],[2,1]]))

# Time Complexity: O(E), where E is number of pairs (edges)
# Space Complexity: O(E) for storing graph and recursion stack
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
