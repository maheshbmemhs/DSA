A = "abbcdgf"
B = "bbadcgf"

# dp= {}
# def lcs(n,m):
#
#     if n==0 or m==0:
#         return 0
#
#     if dp.get((n,m),None)!=None:
#         return dp[(n,m)]
#
#     if A[n-1]==B[m-1]:
#         ans = 1+lcs(n-1,m-1)
#     else:
#         a1 = lcs(n-1,m)
#         a2 = lcs(n,m-1)
#         ans = max(a1,a2)
#     dp[(n,m)] = ans
#     return ans
#
n = len(A)
m=len(B)
# print(lcs(n,m))


dp = [[0 for _ in range(m+1)] for _ in range(n+1)]

for i in range(1,n+1):
    for j in range(1,m+1):
        if A[i-1]==B[j-1]:
            dp[i][j] = dp[i-1][j-1]+1
        else:
            dp[i][j] = max(dp[i-1][j],dp[i][j-1])

print(dp[n][m])