A = [
    [-2, -3, 3],
    [-5, -10, 1],
    [10, 30, -5]
]
hm={}
import copy
def maxpath(i,j):
    if i==0 and j==0:
         r = (A[0][0],copy.deepcopy([]))
         return r

    if i<0 or j<0:
        return (float('-inf'),None)

    if hm.get((i,j),None)!=None:
        return hm[(i,j)]

    m1 = maxpath(i, j-1)
    m2 = maxpath(i-1, j)
    path = None
    penalty = 0
    if m1[0]>m2[0]:
        path=m1[1]+[A[i][j-1]]
        penalty = m1[0]+A[i][j]
    else:
        path = m2[1]+[A[i-1][j]]
        penalty = m2[0]+A[i][j]

    hm[(i,j)] = (penalty,copy.deepcopy(path))

    return (penalty,copy.deepcopy(path))


pathlist = maxpath(len(A)-1,len(A[0])-1)
print(pathlist)
pathlist = pathlist[1]+[ A[len(A)-1][len(A[0])-1] ]

sum1 = []
for i in range(0,len(pathlist)):
    if i==0:
        sum1.append(pathlist[0])
    else:
        sum1.append(sum1[i-1]+pathlist[i])

print(min(sum1))


