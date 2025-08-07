
def adjacent(A):

    temp = []
    for i in range(0, len(A[0])):
        temp.append(max(A[0][i], A[1][i]))

    n = len(temp)

    dp = [0] * n

    dp[n - 1] = temp[n - 1]
    dp[n - 2] = temp[n - 2]

    t = float('-inf')
    for i in range(n-3, -1, - 1):
        for j in range(i + 2, n):
            t = max(t, dp[j])
        dp[i] = temp[i]+t

    return max(dp[0],dp[1])


def adjacent_opt(A):
    temp = []
    for i in range(0, len(A[0])):
        temp.append(max(A[0][i], A[1][i]))

    n = len(temp)

    dp = [0] * (n)

    dp[n - 1] = temp[n - 1]
    dp[n - 2] = temp[n - 2]

    j=n-1
    for i in range(n-3, -1, - 1):
        dp[i]=dp[j]+temp[i]
        if dp[i+1]>dp[j]:
            j=i+1

    return max(dp[0],dp[1])


A = [[31,83,65,30,15],
     [66,89,0,43,15]]
# print(adjacent(A))

print(adjacent_opt(A))