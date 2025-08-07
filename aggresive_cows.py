# backtracking approach
import copy
A=[1,2,4,8,9]
m = 3
cows_int = 1
cp = 1
n = len(A)
#float('-inf')
cowa=[]
cowa.append(A[0])

def cows_stall_p(cp, cowa):
    if len(cowa) == m:
        min_d = float('inf')
        for i in range(1,m):
            temp = cowa[i] - cowa[i-1]
            if min_d>temp:
                min_d = temp

        return min_d
    if cp == n:
        return float('-inf')

    temp = copy.deepcopy(cowa)
    temp.append(A[cp])
    x = cows_stall_p(cp + 1, temp)
    y = cows_stall_p(cp + 1, cowa)

    return max(x, y)


print(cows_stall_p(cp,cowa ))