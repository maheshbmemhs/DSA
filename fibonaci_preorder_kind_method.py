def fibon(x,y,ans,n):
    if len(ans)==n:
        return ans
    ans.append(x+y)
    return fibon(y,x+y, ans, n)


ans =[0,1]
n=10
print(fibon(0,1,ans,n))