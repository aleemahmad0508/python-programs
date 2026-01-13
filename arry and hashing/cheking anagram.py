
#sortion process

# def  angram(s,t):
#     if len(s)!=len(t):
#         return False
#     return sorted(s)==sorted(t)

# s=input("enter first string :")
# t=input("enter second string :")
# print(angram(s,t))



# hash maps

def isAnagram(s,t):
        if len(s) != len(t):
            return False

        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        return countS == countT
s=input("enter first string :")
t=input("enter second string :")
print(isAnagram(s,t))



# using arry
# def isAnagram(s,t) -> bool:
#         if len(s) != len(t):
#             return False

#         count = [0] * 26
#         for i in range(len(s)):
#             print(ord(s[i]),ord('a'))
#             count[ord(s[i]) - ord('a')] += 1
#             count[ord(t[i]) - ord('a')] -= 1
    

#         for val in count:
#             if val != 0:
#                 return False
#         return True

# s=input("enter first string :")
# t=input("enter second string :")
# print(isAnagram(s,t))