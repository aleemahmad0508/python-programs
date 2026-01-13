# function climbStairs(n):

#     // If n is 1 or 2, the answer is n itself
#     // because:
#     // n = 1 → 1 way
#     // n = 2 → 2 ways
#     if n <= 2:
#         return n

#     // create two variables to store previous results
#     // prev1 = ways to reach (n-1)
#     // prev2 = ways to reach (n-2)
#     prev1 = 2
#     prev2 = 1

#     // now start from step 3 up to n
#     for i from 3 to n:

#         // ways to reach current step =
#         // ways(n-1) + ways(n-2)
#         current = prev1 + prev2

#         // move forward:
#         // now current becomes new (n-1)
#         // and old (n-1) becomes new (n-2)
#         prev2 = prev1
#         prev1 = current

#     // after loop, prev1 holds the answer
#     return prev1


def climbing_stair(n):
    if n<=2:
        return n
    else:
        prev1=2
        prev2=1
        
        for i in range(3,n+1):
            current=prev1+prev2
            
            prev2=prev1
            prev1=current
        return prev1
n=int(input("enter a number :"))

print(f"these way to clim to the {n} :{climbing_stair(n)}")





def climbing_stair(n):
    # Base cases
    if n == 1:
        return 1          # Only 1 way: 1
    elif n == 2:
        return 2          # 1+1, 2
    elif n == 3:
        return 4          # 1+1+1, 1+2, 2+1, 3

    # Initialize previous 3 values
    prev3 = 1  # ways to reach step 1
    prev2 = 2  # ways to reach step 2
    prev1 = 4  # ways to reach step 3

    # Loop from step 4 to n
    for i in range(4, n+1):
        current = prev1 + prev2 + prev3  # formula for 1,2,3 moves

        # Shift the previous values
        prev3 = prev2
        prev2 = prev1
        prev1 = current

    return prev1

# Input
n = int(input("Enter a number: "))

# Output
print(f"Number of ways to climb {n} steps (1,2,3 allowed): {climbing_stair(n)}")





