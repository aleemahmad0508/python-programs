def  tri_fabnochi(n):
   
    if n==0:
        return 0
    elif n<=2:
        return 1
    prev1=1
    prev2=1
    prev3=0
    for i in range(3,n+1):
        Tri_fabnocci=prev1+prev2+prev3
        prev3=prev2
        prev2=prev1
        prev1=Tri_fabnocci
    return Tri_fabnocci
n=int(input("enter  a number :"))
print(tri_fabnochi(n))





def tri_fabnochi(n):
    prev3 = 0  # T0
    prev2 = 1  # T1
    prev1 = 1  # T2

    for i in range(n):
        print(prev3, end=" ")   # print the current term

        # calculate next tribonacci number
        next_val = prev1 + prev2 + prev3

        # shift values
        prev3 = prev2
        prev2 = prev1
        prev1 = next_val


n = int(input("enter range of Tribonacci: "))
tri_fabnochi(n)
