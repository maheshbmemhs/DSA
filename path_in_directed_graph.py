A = 5
B = [[1, 2],
     [4, 1],
     [2, 4],
     [3, 4],
     [5, 2],
     [1, 3]]

from collections import deque
# hmgp={}
#
# for x in B:
#     if hmgp.get(x[0],None)!=None:
#         hmgp[x[0]].append(x[1])
#     else:
#         hmgp[x[0]] = [x[1]]

gp = [[] for _ in range(A+1)]

for x in B:
    gp[x[0]].append(x[1])
print(gp)

q=deque()
q.append(1)
visited =[False for _ in range(A+1)]
visited[1]=True
flag = False
while len(q)!=0:
    if q[0]==A:
        flag = True
        break
    u = q.popleft()

    for x in gp[u]:
        if not visited[x]:
            q.append(x)
            visited[x] = True

if flag:
    print(1)
else:
    print(0)





