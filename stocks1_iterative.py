import copy

A =[1,2] #[2, 8, 4, 1, 6]#[1, 4, 5, 2, 4]
n=len(A)

dp =[[0 for _ in range(n)]  for _ in range(2) ]

for i in reversed(range(0,n-1)):
    for j in range(i+1,n):
        ans1 = 0
        if A[i]<A[j]:
            ans1 = A[j]-A[i]
        dp[0][j] = max(ans1,dp[1][j],dp[0][j-1])
    del dp[1]
    dp.insert(0,[0 for _ in range(n)])
    # temp = copy.deepcopy(dp[0])
    # dp[0]=copy.deepcopy(dp[1])
    # dp[1]=copy.deepcopy(temp)

print(dp)
print(dp[1][n-1])
