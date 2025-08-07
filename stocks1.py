# A = [2, 8, 4, 1, 6]
A = [1, 4, 5, 2, 4]
n=len(A)
dp ={}
def maxs(i,j):
    if i>=j:
        return 0
    if dp.get((i,j),None)!=None:
        return dp[(i,j)]

    ans1 = 0
    if A[i]<A[j]:
        ans1 = A[j]-A[i]
    ans2 = maxs(i+1,j)
    ans3 = maxs(i,j-1)
    ans = max(ans1, ans2, ans3)
    dp[(i,j)] = ans


    return ans

print(maxs(0,n-1))