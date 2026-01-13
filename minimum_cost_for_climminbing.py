def minCostClimbingStairsOptimized(cost):
    n = len(cost)
    if n == 0:
        return 0
    if n == 1:
        return cost[0]
    minCost=[0]*(n+1)

    for i in range(2, n+1):
        minCost[i]=min(cost[i-1]+minCost[i-1],cost[i-2]+minCost[i-2])
    return minCost[n]

# Example
cost = [10,15,20,30]

print(minCostClimbingStairsOptimized(cost))  # Output: 30
