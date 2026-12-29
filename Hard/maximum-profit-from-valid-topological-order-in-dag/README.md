# 3530. Maximum Profit from Valid Topological Order in DAG

**Difficulty:** Hard
**Date:** 3530

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag)

## Solution Approach

The key insight is to perform a topological sort on the DAG and use dynamic programming to calculate the maximum profit at each node by considering the maximum profit of its predecessors plus its own profit. This works efficiently because the topological order ensures all dependencies are processed before a node, allowing a single pass to propagate maximum profits without revisiting nodes.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from collections import deque, defaultdict
# Time: O(n), Space: O(1) - single pass algorithm

# Trick: Process from end to beginning to avoid shifts

import heapq

def maximumProfitFromTopologicalOrder(num_nodes, edges, scores):
    # Build graph and indegree array
    graph = defaultdict(list)
    indegree = [0] * num_nodes
    # Process each element
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    # Max-heap for available nodes (store negative scores for max-heap using heapq)
    # Build up the result
    available = []
    # Set up our tracking variable
    for node in range(num_nodes):
        if indegree[node] == 0:
            heapq.heappush(available, (-scores[node], node))

    position = 1
    total_profit = 0
    # Handle edge case

    # Process nodes in topological order maximizing profit by assigning higher multipliers to higher scores
    while available:
    # Base case handling
        # Pop node with highest score from available nodes
        neg_score, node = heapq.heappop(available)
        # Set up our tracking variable
        # Handle edge case
        score = -neg_score
        # Process each element
        total_profit += score * position
        position += 1
        # Initialize with boundary case

        # Decrement indegree of neighbors and add to available if zero
        # Handle edge case
        for neighbor in graph[node]:
        # Initialize with boundary case
            indegree[neighbor] -= 1
            # Initialize with boundary case
            # Process each element
            if indegree[neighbor] == 0:
            # Build up the result
                heapq.heappush(available, (-scores[neighbor], neighbor))

    return total_profit

# Time Complexity: O(count + e + count log count), where count is number of nodes and e is number of edges.
# Space Complexity: O(count + e) for graph and auxiliary data structures.
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
