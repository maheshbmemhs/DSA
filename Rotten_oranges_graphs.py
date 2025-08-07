A = [   [2, 1, 1],
        [0, 1, 1],
        [1, 0, 1]   ]

from collections import deque
q =deque()
visited=set()
n=len(A)
m=len(A[0])
for i in range(n):
    for j in range(m):
        if A[i][j]==2:
            q.append((i,j,0))

ans =float('-inf')
while len(q)!=0:
    so = q[0]
    q.popleft()
    x = [-1, 0, 1, 0]
    y = [0, -1, 0, 1]
    for i,j in zip(x,y):
        ne = (so[0]+i,so[1]+j,so[2]+1)
        if ne[0]>=0 and ne[1]>=0 and ne[0]<n and ne[1]<m:
            if A[ne[0]][ne[1]]!=2 and A[ne[0]][ne[1]] == 1:
                q.append((ne[0],ne[1],ne[2]))
                A[ne[0]][ne[1]] = 2
                ans = max(ans,ne[2])



for i in range(n):
    for j in range(m):
        if A[i][j]==1:
            print(-1)
            break

print(ans)