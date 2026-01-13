# from collections import defaultdict

# def Group_anagram(arry):
#     res = defaultdict(list)
#     for s in arry:
#         sortedS = tuple(sorted(s))   # convert list → tuple
#         res[sortedS].append(s)
#     return list(res.values())

# arry = ["aleem", "leema", "ak", "ka"]
# print(Group_anagram(arry))


from collections import defaultdict
def group_anagram(arry):
    res=defaultdict(list)
    for s in arry:
        count=[0]*26
        
        for c in s:
            count[ord(c)-ord('a')]+=1
        res[tuple(count)].append(s)
       
    return list(res.values())

arry = ["aleem", "leema", "ak", "ka"]
print(group_anagram(arry))