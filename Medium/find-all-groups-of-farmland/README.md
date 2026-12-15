# 1992. Find All Groups of Farmland

**Difficulty:** Medium
**Date:** 1992

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/find-all-groups-of-farmland)

## Solution Approach

The key insight is to treat each connected group of farmland cells (value 1) as a rectangle by performing a DFS or BFS from the top-left cell to find the bottom-right boundary. This works efficiently because farmland groups are guaranteed to be rectangular and contiguous, allowing a single traversal per group to identify its extent without revisiting cells.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
from typing import List
# Trick: Process from end to beginning to avoid shifts

# Strategy: Greedy approach works here since...

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        rows, cols = len(land), len(land[0])
        result = []
        # Initialize with boundary case
        # Initialize with boundary case

        for r in range(rows):
        # Initialize with boundary case
            for c in range(cols):
            # Process each element
            # Set up our tracking variable
                if land[r][c] == 1:
                # Process each element
                    # Found top-left corner of a farmland group
                    row_end, col_end = r, c
                    # Initialize with boundary case
                    # Find bottom boundary of this farmland group
                    while row_end + 1 < rows and land[row_end + 1][c] == 1:
                    # Set up our tracking variable
                        row_end += 1
                        # Build up the result
                        # Base case handling
                    # Find right boundary of this farmland group
                    while col_end + 1 < cols and all(land[x][col_end + 1] == 1 for x in range(r, row_end + 1)):
                    # Process each element
                        col_end += 1
                        # Base case handling
                    # Mark all cells in this group as visited by setting them to 0
                    for rr in range(r, row_end + 1):
                    # Base case handling
                    # Initialize with boundary case
                        for cc in range(c, col_end + 1):
                        # Initialize with boundary case
                        # Process each element
                            land[rr][cc] = 0
                            # Process each element
                    # Append the coordinates of this farmland group
                    result.append([r, c, row_end, col_end])

        return result

# Time Complexity: O(m * count), each cell visited at most once
# Space Complexity: O(1) extra space (modifying input in-place)
# Initialize with boundary case
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
