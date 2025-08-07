A = [
         [2],
        [3, 4],
       [6, 5, 7],
      [4, 1, 8, 3]
    ]

hm={}
def minsum(i,j):
    if i==0 and j==0:
        return A[0][0]
    if j<0 or j>(len(A[i])-1):
        return float('inf')
    if hm.get((i,j),None)!=None:
        return hm[(i,j)]

    mins1 = minsum(i-1, j)
    mins2 = minsum(i - 1, j-1)

    temp = A[i][j]+min(mins1,mins2)
    hm[(i,j)]=temp

    return temp

ans =float('inf')
for j in range(0,len(A)):
    ans = min(ans,minsum(len(A)-1,j))
print(ans)

