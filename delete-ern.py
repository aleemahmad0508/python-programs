def deleteAndEarn(nums):
    if not nums:
        return 0
    
    max_num = max(nums)
    points = [0] * (max_num + 1)
    
    # Sum points for each number
    for num in nums:
        points[num] += num
    
    prev2 = points[0]
    prev1 = max(points[0], points[1])
    
    for i in range(2, len(points)):
        current = max(prev1, prev2 + points[i])
        prev2 = prev1
        prev1 = current
    
    return prev1

# Examples
print(deleteAndEarn([3,4,2]))            # Output: 6
print(deleteAndEarn([2,2,3,3,3,4]))      # Output: 9
