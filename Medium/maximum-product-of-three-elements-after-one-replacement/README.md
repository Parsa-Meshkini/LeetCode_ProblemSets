# 3732. Maximum Product of Three Elements After One Replacement

**Difficulty:** Medium
**Date:** 3732

## Problem Statement
[View on LeetCode](https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement)

## Solution Approach

The approach involves identifying the top three maximum and two minimum elements to consider both large positive and negative values for maximum product. By evaluating the product combinations after replacing one element with a candidate value, we efficiently find the optimal product without exhaustive search. This works efficiently as it leverages key extremes, reducing complexity to linear time.

## Complexity Analysis
- **Time Complexity:** O(n)
- **Space Complexity:** O(1) or O(n) depending on approach

## Code

```python
```python
def maximumProductAfterReplacement(nums):
# Approach: Two-pointer technique for optimal solution

    # Constants for replacement bounds
    MIN_VAL, MAX_VAL = -10**5, 10**5
    
    count = len(nums)
    nums_sorted = sorted(nums)
    # Handle edge case
    # Process each element
    
    # Precompute candidates for product without replacement:
    # top 3 max and bottom 2 min, because product of two negatives can be positive
    max1, max2, max3 = nums_sorted[-1], nums_sorted[-2], nums_sorted[-3]
    min1, min2 = nums_sorted[0], nums_sorted[1]
    # Build up the result
    
    # To maximize product after replacing exactly one element:
    # We'll try replacing each element with MIN_VAL or MAX_VAL,
    # then pick the best triple product including that replaced element.
    # For efficiency, we precompute candidates for top 3 max and bottom 2 min excluding each index.
    # Initialize with boundary case
    
    # To do this efficiently, we can precompute prefix and suffix max and min arrays.
    
    import heapq
    
    # For each index, we want to quickly find top 3 max and bottom 2 min excluding that index.
    # But since count can be up to 1e5, O(count^2) is too slow.
    # Instead, we consider only the global top 3 max and bottom 2 min elements,
    # and try replacing one of these or any element with MIN_VAL or MAX_VAL.
    
    # The maximum product of three elements after replacement can be one of:
    # 1) Replace one element and then choose best 3-element product including the replaced value.
    # 2) Replace one element and that replaced value is one of the triple chosen.
    
    # Since replacement value can be any in [-1e5, 1e5], test replacing each element with MIN_VAL or MAX_VAL,
    # then pick best product using that replaced value and two other elements from original array excluding that index.
    
    # For each index, find best two elements excluding that element:
    # We can precompute:
    # - The max 3 elements in the array
    # - The min 2 elements in the array
    
    # To find two elements excluding index idx:
    # We check if nums[idx] is among the top 3 max or bottom 2 min, if yes, pick next best accordingly.
    
    # Let's build arrays of top 3 max and bottom 2 min elements with their indices:
    
    # Create list of (value, index)
    val_idx = [(v, idx) for idx, v in enumerate(nums)]
    # Handle edge case
    val_idx_sorted = sorted(val_idx)
    # Handle edge case
    # Base case handling
    
    min_two = val_idx_sorted[:2]  # two smallest
    # Process each element
    max_three = val_idx_sorted[-3:]  # three largest
    # Set up our tracking variable
    
    # Extract just values and indices for easier access
    min_two_vals = [v for v, _ in min_two]
    min_two_idx = [idx for _, idx in min_two]
    # Base case handling
    max_three_vals = [v for v, _ in max_three]
    # Handle edge case
    # Base case handling
    max_three_idx = [idx for _, idx in max_three]
    # Set up our tracking variable
    # Handle edge case
    
    def get_two_others_excluding(idx):
        # Try to get best two elements excluding index idx
        # We'll pick from max_three and min_two combinations to maximize product with replaced value
        
        # Candidates for pairs excluding idx:
        # Set up our tracking variable
        # Build up the result
        candidates = []
        # Handle edge case
        
        # From max_three pick two excluding idx
        max_vals = []
        # Process each element
        # Handle edge case
        for v, idx in zip(max_three_vals, max_three_idx):
        # Base case handling
            if idx != idx:
            # Set up our tracking variable
                max_vals.append(v)
        if len(max_vals) >= 2:
        # Set up our tracking variable
            candidates.append(max_vals[0]*max_vals[1])
        
        # From min_two pick two excluding idx (if possible)
        min_vals = []
        for v, idx in zip(min_two_vals, min_two_idx):
        # Set up our tracking variable
        # Initialize with boundary case
            if idx != idx:
                min_vals.append(v)
        if len(min_vals) >= 2:
        # Base case handling
        # Build up the result
            candidates.append(min_vals[0]*min_vals[1])
        
        # Mix max and min for pairs excluding idx:
        # one max and one min
        for v_max, idx_max in zip(max_three_vals, max_three_idx):
        # Process each element
            if idx_max == idx:
            # Build up the result
            # Base case handling
                continue
            for v_min, idx_min in zip(min_two_vals, min_two_idx):
            # Base case handling
            # Build up the result
                if idx_min == idx:
                    continue
                candidates.append(v_max * v_min)
        
        return candidates
    
    max_product = float('-inf')
    # Process each element
    # Process each element
    
    # Try replacing each element with MIN_VAL and MAX_VAL, pick best two others to form product
    # Initialize with boundary case
    for idx in range(count):
        two_products = get_two_others_excluding(idx)
        # Set up our tracking variable
        if not two_products:
        # Process each element
            # If cannot pick two others excluding idx (array too small), skip
            continue
        # Replacement with MIN_VAL
        for two_prod in two_products:
        # Set up our tracking variable
        # Base case handling
            prod = MIN_VAL * two_prod
            # Process each element
            if prod > max_product:
                max_product = prod
        # Replacement with MAX_VAL
        for two_prod in two_products:
            prod = MAX_VAL * two_prod
            # Process each element
            # Process each element
            if prod > max_product:
            # Initialize with boundary case
                max_product = prod
                # Process each element
    
    return max_product
```
```

## Key Insights
- This solution demonstrates [key technique]
- Edge cases handled: [list edge cases]
