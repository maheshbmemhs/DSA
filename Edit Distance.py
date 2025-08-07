#### edit distance


A = "Anshuman"
B = "Antihuman"
dp={}
def ED(n,m):

    if n==0 and m==0:
        return 0
    if n==0:
        return 1*(m)
    if m==0:
        return 1*(n)

    if dp.get((n,m),None)!=None:
        return dp[(n,m)]

    if A[n-1]==B[m-1]:
        ans = ED(n-1,m-1)
    else:
        a1 = ED(n,m-1)+1 #insert
        a2 = ED(n-1,m)+1 #delete
        a3 = ED(n-1,m-1)+1 #replace
        ans = min(a1,a2,a3)
    dp[(n, m)] = ans
    return ans

n=len(A)
m=len(B)
print(ED(n, m))