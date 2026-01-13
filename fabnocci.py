def fabnocci():   
    n=int(input("enter a number :"))
    if n<2:
        return n
    prev1=1
    prev2=0
    for i in range(2,n+1):
        fabnocci_term=prev1+prev2
        prev2=prev1
        prev1=fabnocci_term

    return fabnocci_term
print(fabnocci())



# to find fabnocci series




def fabnocci():   
    n=int(input("enter a number :"))
    prev1=1
    prev2=0
    for i in range(n):
        print(prev2,end=" ")
        fabnocci_term=prev1+prev2
        prev2=prev1
        prev1=fabnocci_term


fabnocci()