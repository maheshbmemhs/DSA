A =[2,1] #[2,8,4,1,6,7]
# A = [1, 2, 3, 4]
n = len(A)
dp={}
def mxp(i,buy):
    if i==n:
        return 0
    if dp.get((i,buy),None)!=None:
        return dp[(i,buy)]
    ans1=0
    ans2=0
    ans3=0

    ans1 = mxp(i+1,buy)

    if buy==0:
        ans2 = -A[i]+mxp(i+1,1)
    if buy== 1:
        ans3 = A[i]+mxp(i+1,0)

    ans = max(ans1,ans2,ans3)
    dp[(i,buy)]=ans
    return ans

print(mxp(0,0))