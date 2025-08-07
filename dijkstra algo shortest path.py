### dijkstra shortest path
from heapq import heappush, heappop

# A = 6
# B = [   [0, 4, 9],
#         [3, 4, 6],
#         [1, 2, 1],
#         [2, 5, 1],
#         [2, 4, 5],
#         [0, 3, 7],
#         [0, 1, 1],
#         [4, 5, 7],
#         [0, 5, 1] ]
# C = 4
A = 5
B = [   [0, 3, 4],
        [2, 3, 3],
        [0, 1, 9],
        [3, 4, 10],
        [1, 3, 8] ]
C = 4
import heapq

h = []
gp = [[] for _ in range(A)]

for x in B:
    gp[x[0]].append((x[1],x[2]))
    gp[x[1]].append((x[0], x[2]))

print(gp)

for x in gp[C]:
    heappush(h,(x[1],x[0]))
dist = [float('inf') for _ in range(A)]
dist[C]=0

while len(h)!=0:
    u=heappop(h)
    if dist[u[1]]>u[0]:
        dist[u[1]]=u[0]

        for v in gp[u[1]]:
            heappush(h,(v[1]+u[0],v[0]))

print(dist)