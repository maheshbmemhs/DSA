A = [1, 5, 2, 5, 6]
N=len(A)
plr = N
dp={}
def maxp(N,plr):
    if N==0 or plr==0:
        return 0
    if dp.get((N,plr),None)!=None:
        return dp[(N,plr)]

    if plr>=N:
        ans = max(maxp(N,plr-N)+A[N-1],maxp(N-1,plr))
    else:
        ans =  maxp(N - 1, plr)
    dp[(N,plr)] = ans
    return ans

print(maxp(N,plr))