from heapq import heappush, heappop

A = 6
B = [[6, 3],
     [6, 1],
     [5, 1],
     [5, 2],
     [3, 4],
     [4, 2]]

gp = [[] for _ in range(0,A+1)]

indegree=[0 for _ in range(A+1)]
for x in B:
    gp[x[0]].append(x[1])
    indegree[x[1]] += 1
# gp = [sorted(x) for x in gp]

# print(gp)
# print(indegree)
# from collections import deque
# d = deque()

import heapq
h = []
for i in range(1,A+1):
    if indegree[i]==0:
        # d.append(i)
        heappush(h,i)
ans = []
while len(h)!=0:
    u = heappop(h)

    ans.append(u)
    for v in gp[u]:
        indegree[v]-=1
        if indegree[v]==0:
            # d.append(v)
            heappush(h,v)

print(ans)