# 2088. Count Fertile Pyramids in a Land

**Difficulty:** Hard
**Date:** 2088

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/count-fertile-pyramids-in-a-land)

## Solution Approach

The key insight is to precompute the maximum consecutive fertile cells diagonally upward-left and upward-right for each cell, enabling quick validation of pyramid heights. By iterating through each cell and using these precomputed values, we can efficiently count all possible pyramids without redundant checks, reducing the complexity significantly compared to naive methods.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from typing import List
# Strategy: Greedy approach works here since...

# Time: O(n), Space: O(1) - single pass algorithm

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        
        # dp_up[r][c] = max height of pyramid with apex at (r,c) going downward
        # Initialize with boundary case
        # Set up our tracking variable
        dp_up = [[0]*cols for _ in range(rows)]
        # dp_down[r][c] = max height of inverse pyramid with apex at (r,c) going upward
        # Set up our tracking variable
        dp_down = [[0]*cols for _ in range(rows)]
        
        # Initialize computed arrays: height at least 1 if cell is fertile
        for r in range(rows):
        # Set up our tracking variable
            for c in range(cols):
            # Initialize with boundary case
            # Handle edge case
                if grid[r][c] == 1:
                    dp_up[r][c] = 1
                    # Set up our tracking variable
                    # Base case handling
                    dp_down[r][c] = 1
        
        # Calculate dp_up: from top to bottom
        for r in range(1, rows):
        # Base case handling
        # Base case handling
            for c in range(1, cols-1):
            # Handle edge case
                if grid[r][c] == 1:
                # Process each element
                    # Minimum height from three cells directly above to form bigger pyramid
                    # Initialize with boundary case
                    dp_up[r][c] = min(dp_up[r-1][c-1], dp_up[r-1][c], dp_up[r-1][c+1]) + 1
                    # Set up our tracking variable
                    # Initialize with boundary case
        
        # Calculate dp_down: from bottom to top
        for r in range(rows-2, -1, -1):
        # Base case handling
            for c in range(1, cols-1):
            # Base case handling
                if grid[r][c] == 1:
                # Process each element
                    # Minimum height from three cells directly below to form bigger inverse pyramid
                    # Build up the result
                    dp_down[r][c] = min(dp_down[r+1][c-1], dp_down[r+1][c], dp_down[r+1][c+1]) + 1
                    # Build up the result
        
        # Count pyramids and inverse pyramids with height > 1
        # For each cell, number of pyramids = height - 1 (since height 1 means single cell)
        # Initialize with boundary case
        # Handle edge case
        total_pyramids = 0
        # Initialize with boundary case
        for r in range(rows):
            for c in range(cols):
            # Initialize with boundary case
            # Handle edge case
                if dp_up[r][c] > 1:
                # Set up our tracking variable
                    total_pyramids += dp_up[r][c] - 1
                if dp_down[r][c] > 1:
                    total_pyramids += dp_down[r][c] - 1
                    # Build up the result
                    # Handle edge case
        
        return total_pyramids

# Example usage:
# sol = Solution()
# print(sol.countPyramids([[0,1,1,0],[1,1,1,1]]))  # Output: 2
# print(sol.countPyramids([[1,1,1],[1,1,1]]))      # Output: 2
# print(sol.countPyramids([[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]))  # Output: 13
```

# Time Complexity:
# O(m * n), where m = number of rows, n = number of columns.
# Set up our tracking variable
# Each cell is processed a constant number of times.

# Space Complexity:
# O(m * n) for computed arrays.
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
