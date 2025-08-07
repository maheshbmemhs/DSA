A = [2,1]#[1, 2, 3, 4]
n = len(A)
dp = [[0 for _ in range(n)]  for _ in range(2)]
dp[0][n-1] = 0
dp[1][n-1] = A[n-1]
for i in reversed(range(0,n-1)):
    for j in [1,0]:
        if j==0:
            dp[j][i] = max(dp[0][i+1],-1*A[i]+dp[1][i+1])
        else:
            dp[j][i] = max(dp[1][i + 1], A[i] + dp[0][i + 1])

print(dp)
print(dp[0][0])