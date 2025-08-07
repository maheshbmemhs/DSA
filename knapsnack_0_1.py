# A = [12, 20, 15,6,10]
# B = [3, 6, 5,2,4]
# C = 8
A = [60, 100, 120]
B = [10, 20, 30]
C = 50
v = A
w = B

n = len(v)
dp = [[0 for _ in range(C+1)] for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(1,C+1):
        if j>=w[i-1] :
            dp[i][j] = max(dp[i-1][j-w[i-1]]+v[i-1], dp[i-1][j] )
        else:
            dp[i][j] =  dp[i-1][j]

print(dp)
print(dp[n][C])