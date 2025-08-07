import sys
sys.setrecursionlimit(10**6)
A = [
    [1, 1, 0, 0, 0],
    [0, 1, 0, 0, 0],
    [1, 0, 0, 1, 1],
    [0, 0, 0, 0, 0],
    [1, 0, 1, 0, 1]
]
n=len(A)
m=len(A[0])
visited=set()

#### dfs solution
def dfs(source):

    x = [-1,0,1,0,-1,1,-1,1]
    y = [0,-1,0,1,-1,1,1,-1]

    for i,j in zip(x,y):
        neigh = (source[0]+i,source[1]+j)
        if neigh[0]>=0 and neigh[1]>=0 and neigh[0]<n and neigh[1]<m:
            if A[neigh[0]][neigh[1]]==1 and neigh not in visited:
                visited.add(neigh)
                dfs(neigh)


cnt=0
for i in range(n):
    for j in range(m):
        if A[i][j]==1 and (i,j) not in visited :
            cnt += 1
            dfs((i,j))

print(cnt)


