import copy
A='cac'
B = '*??a?'
C = copy.deepcopy(A)
A = copy.deepcopy(B)
B = copy.deepcopy(C)
n = len(A)
m = len(B)

dp = [[False for _ in range(m + 1)] for _ in range(n + 1)]
dp[0][0] = True

for i in range(1,len(A)+1):
    if A[i-1] == '*':
        dp[i][0] = True
    else:
        break

for i in range(1, n + 1):
    for j in range(1, m + 1):
        if A[i - 1] == B[j - 1] or A[i - 1] == '?':
            dp[i][j] = dp[i - 1][j - 1]
        elif A[i - 1] == '*':
            dp[i][j] = dp[i - 1][j] | dp[i][j - 1]
        else:
            dp[i][j] = False

if dp[n][m]:
    print(1)
else:
    print(0)
