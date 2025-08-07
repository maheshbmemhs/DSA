A = [1, 2, 3]
B = 4

N = len(A)

dp = [ [0 for _ in range(B+1)] for _ in range(N+1) ]
for i in range(N+1):
    dp[i][0]=1

dp[0][0]=0

for i in range(1,N+1):
    for j in range(1,B+1):
        if j>=A[i-1]:
            dp[i][j] = dp[i][j-A[i-1]] + dp[i-1][j]
        else:
            dp[i][j] = dp[i - 1][j]

print(dp)
print(dp[N][B])