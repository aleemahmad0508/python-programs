def Top_k_frequency(nums,k):
    count={}
    for num in nums:
        count[num]=1+count.get(num,0)

    buket=[[] for i in range(len(num)+1)]
    for val,countt in  count.items():
        buket[count].append(val)
    
    res=[]
    for i in range(len(buket)-1,0,-1):
        for num in buket[i]:
            res.append(num)
            if len(res)==k:
                return res
num=[2,2,3,4,5,5,5,6,6]
k=2
print(Top_k_frequency(num,k))