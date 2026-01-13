def rob(nums):
    n = len(nums)
    if n == 0:
        return 0
    if n == 1:
        return nums[0]
    
    # Initialize first two houses
    prev2 = nums[0]       # max money two houses before
    prev1 = max(nums[0], nums[1])  # max money one house before

    for i in range(2, n):
        current = max(prev1, prev2 + nums[i])
        prev2 = prev1
        prev1 = current

    return prev1

# Example 1
nums = [1,2,3,1]
print(rob(nums))  # Output: 4

# Example 2
nums = [2,7,9,3,1]
print(rob(nums))  # Output: 12
