A = "bebeeed"
dp={}
def lps(i,j):
    if i==j:
        return 1
    if i>j:
        return 0
    if dp.get((i,j),None)!=None:
        return dp[(i,j)]

    ans = 0
    if A[i]==A[j]:
        ans=2+lps(i+1,j-1)
    else:
        ans = max(lps(i+1,j),lps(i,j-1))

    dp[(i,j)]=ans
    return ans

print(lps(0,len(A)-1))