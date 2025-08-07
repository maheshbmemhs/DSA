####MST , Prim's algo
from heapq import heappush, heappop

A = 3
B = [   [1, 2, 14],
        [2, 3, 7],
        [3, 1, 2]   ]
# A = 3
# B = [   [1, 2, 20],
#         [2, 3, 17]  ]

gp = [[] for _ in range(A+1)]

for x in B:
    gp[x[0]].append((x[2],x[1]))
    gp[x[1]].append((x[2], x[0]))

# print(gp)

h=[]

visited = set()
cost = 0

for v in gp[1]:
    heappush(h,v)
visited.add(1)

while len(h)!=0:
    u = h[0]
    heappop(h)
    if u[1] not in visited:
        cost+=u[0]
        visited.add(u[1])
        for v in gp[u[1]]:
            heappush(h,v)

print(cost)

