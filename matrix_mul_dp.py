import sys
sys.setrecursionlimit(10**6)
A = [40, 20, 30, 10, 30]

B = []
dp={}
for i in range(0,len(A)-1):
    B.append((A[i],A[i+1]))
n=len(B)

def mincost(i,j):
    if i>=j:
        return (0,B[i])
    ans = float('inf')
    # if dp.get((i,j),None)!=None:
    #     return dp[(i,j)]

    fans=[]
    for k in range(i,j):
        ot1 = mincost(i,k)
        ot2 = mincost(k+1,j)
        temp = ot1[0]+ot2[0]+ot1[1][0]*ot2[1][1]*ot1[1][1]
        if temp<ans:
            fans=(temp,(ot1[1][0],ot2[1][1]))
            ans=temp
    # dp[(i,j)]=fans
    return fans

print(mincost(0,n-1))
