# def hasDuplicates(num):
#     for i in range(len(num)):
#         for j in range(i+1,len(num)):
#             if num[i]==num[j]:
#                 return True 
#     return False
# num=[0,3,2,4,3,2,5]
# print("IS arry contain duplicate or not :",hasDuplicates(num))


# sorting process

# def has_Duplicates(nums):
#     nums.sort()
#     for i in range(1,len(num)):
#         if nums[i]==nums[i-1]:
#             return True
        
#     return False


# num=[0,3,2,4,6,5,5]
# print("IS arry contain duplicate or not :",has_Duplicates(num))




# hash set
# very very best solution

def has__Duplicates(nums):
    seen=set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

num=[0,3,2,4,5,4]
print("IS arry contain duplicate or not :",has__Duplicates(num))



# # hash set length
# def has___Duplicates(nums):
#     return len(set(nums))<len(num)
# num=[0,3,2,4,5,4]
# print("IS arry contain duplicate or not :",has___Duplicates(num))
