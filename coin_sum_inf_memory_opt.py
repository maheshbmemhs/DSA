A = [1, 2, 3]
B = 4

N = len(A)

dp = [[0 for _ in range(B + 1)] for _ in range(2)]
for i in range(2):
    dp[i][0] = 1

dp[0][0] = 0

for i in range(1, N + 1):
    for j in range(1, B + 1):
        if j >= A[i - 1]:
            dp[1][j] = dp[1][j - A[i - 1]] + dp[0][j]
        else:
            dp[1][j] = dp[0][j]

    del dp[0]
    dp.append([0 for _ in range(B + 1)])
    dp[1][0] = 1

# print(dp)
print(dp[0][B])