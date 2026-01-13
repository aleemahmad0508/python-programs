
# def twoSum(nums,target):
#         for i in range(len(nums)):
#             for j in range(i + 1, len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]
#         return []

# num=[1,2,4,5,3,7]
# target=9

# print(twoSum(num,target))


# sorting


# def twoSum(nums,target):
#         A = []
#         for i, num in enumerate(nums):
#             A.append([num, i])

#         A.sort()
#         i, j = 0, len(nums) - 1
#         while i < j:
#             cur = A[i][0] + A[j][0]
#             if cur == target:
#                 return [min(A[i][1], A[j][1]),
#                         max(A[i][1], A[j][1])]
#             elif cur < target:
#                 i += 1
#             else:
#                 j -= 1
#         return []


# num=[1,2,4,5,3,7]
# target=3

# print(twoSum(num,target))





# def twoSum(nums,target):
#         indices = {}  # val -> index

#         for i, n in enumerate(nums):
#             indices[n] = i

#         for i, n in enumerate(nums):
#             diff = target - n
#             if diff in indices and indices[diff] != i:
#                 return [i, indices[diff]]
#         return []

# num=[1,2,4,5,3,7]
# target=3
# print(twoSum(num,target))



def twoSum(nums,target):
        prevMap = {}  

        for i, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i

num=[1,2,4,5,3,7]
target=3
print(twoSum(num,target))