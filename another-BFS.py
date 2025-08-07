A = 6
B = [   [2, 5, 1],
        [1, 3, 1] ,
        [0, 5, 2] ,
        [0, 2, 2] ,
        [1, 4, 1] ,
        [0, 1, 1] ]
C = 3
D = 2
n=A
E=[]
for x in B:
    if x[2]==2:
        E.append([x[0],n,1])
        E.append([n,x[1],1])
        n+=1
    else:
        E.append(x)

gp = [[] for _ in range(n)]
for x in E:
    gp[x[0]].append(x[1])
    gp[x[1]].append(x[0])

from collections import deque
q = deque()
q.append((C,0))
visited =set()
visited.add(C)
ans = -1
while len(q)!=0:
    u = q[0]
    q.popleft()

    for v in gp[u[0]]:
        if v not in visited:
            visited.add(v)
            q.append((v,u[1]+1))
            if v==D:
                ans = u[1]+1


print(ans)