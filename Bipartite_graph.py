# A = 3
# B = [ [0, 1], [0, 2], [1, 2] ]
A = 2
B = [ [0, 1] ]

gp = [[] for _ in range(A)]
for x in B:
    gp[x[0]].append(x[1])
    gp[x[1]].append(x[0])

# print(gp)

from collections import deque
q = deque()
visited = set()
color =set()

def bfs(source):
    q.append((source,0))
    visited.add(source)
    color.add((source,0))

    while len(q)!=0:
        so = q[0]
        q.popleft()

        for ne in gp[so[0]]:
            if ne not in visited:
                q.append((ne,1-so[1]))
                visited.add(ne)
                color.add((ne,1-so[1]))
            else:
                if (ne,1-so[1]) not in color:
                    return False

    return True

# print(bfs(0))

for i in range(A):
    if i not in visited:
        if bfs(i) == False:
            print(False)
            exit(0)

print(True)