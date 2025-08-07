# A = [14,24,18,46,55,53,82,18,101,20,78,35,68,9,16,93,101,85,81,28,78]
# A=[14,24,18,18,20,78,35,68,9,16,28,78]
# A = [14,24,18,46,55,53,82,18,101,20,78,35,68,9,16,93,101]
A = [1, 2, 1, 5]
dp={}
def LIS(n,i):
    if n==0 :
        return 0
    if dp.get((n,i),None)!=None:
        return dp[(n,i)]

    ans1=float('-inf')
    if A[n-1]<A[i-1]:
        ans1 = 1+LIS(n-1,n)

    ans2 = LIS(n-1,i)
    # ans3 = LIS(n-1,n-1)

    ans = max(ans1,ans2)
    dp[(n, i)] = ans
    return ans

n=len(A)
i=n
max1=float('-inf')
for i in reversed(range(1,n+1)):
    max1 = max(max1,LIS(i-1,i))
#     print(LIS(i,i))

# print(LIS(n-1,n)+1)
print(max1+1)