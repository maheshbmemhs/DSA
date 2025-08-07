import copy
A='cac'
B = '*??a?'
C = copy.deepcopy(A)
A = copy.deepcopy(B)
B = copy.deepcopy(C)
n = len(A)
m = len(B)

dp = [[False for _ in range(m + 1)] for _ in range(2)]
dp[0][0] = True
d1 = [False for _ in range(n+1)]
d1[0]=True
for i in range(1,n+1):
    if A[i-1] == '*':
        d1[i] = True
    else:
        break

dp[1][0]=d1[1]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        if A[i - 1] == B[j - 1] or A[i - 1] == '?':
            dp[1][j] = dp[0][j - 1]
        elif A[i - 1] == '*':
            dp[1][j] = dp[0][j] | dp[1][j - 1]
        else:
            dp[1][j] = False

    if i==n:
        continue
    del dp[0]
    dp.append([False for _ in range(m + 1)])
    dp[1][0]=d1[i+1]

if dp[1][m]:
    print(1)
else:
    print(0)
