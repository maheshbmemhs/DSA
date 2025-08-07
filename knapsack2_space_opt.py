A = [6, 10, 12]
B = [10, 20, 30]
C = 50

v = A
w = B

max_value = sum(A)
n = len(v)
dp = [[float('inf') for _ in range(max_value+1)] for _ in range(2)]
for i in range(2):
    dp[i][0] = 0
# print(dp)
for i in range(1,n+1):
    for j in range(1,max_value+1):
        if j>=v[i-1]:
            dp[1][j] = min(dp[0][j-v[i-1]]+w[i-1],dp[0][j])
        else:
            dp[1][j] = dp[0][j]

    del dp[0]
    dp.append([float('inf') for _ in range(max_value+1)])
    dp[1][0]=0

print(dp)
# for j in reversed(range(max_value+1)):
#     min1=float('inf')
#     for i in range(1, n + 1):
#         if dp[i][j]<min1:
#             min1 = dp[i][j]
#
#     if C>=min1:
#         break
# print(j)

for i in reversed(range(len(dp[0]))):
    if dp[0][i]<=C:
        break
print(i)