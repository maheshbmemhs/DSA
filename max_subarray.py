A=[3,2,5,4,6,3,7,2]
B=20
ps=[]
n= len(A)

for i in range(0,n):
    if i==0:
        ps.append(A[0])
    else:
        ps.append(ps[i-1]+A[i])

def check_sum_sub(k):
    for i in range(0,n-k+1):
        if i==0:
            sum = ps[i+k-1]
        else:
            sum = ps[i+k-1]-ps[i-1]

        if sum>B:
            return False
    return True

l=1
r=n
ans = None
while l<=r:
    mid=int((l+r)/2)
    if check_sum_sub(mid):
        l=mid+1
        ans = mid
    else:
        r=mid-1

print(ans)