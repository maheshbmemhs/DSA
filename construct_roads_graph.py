A = 5
B = [
    [1, 3],
    [1, 4],
    [3, 2],
    [3, 5],
]

gp = [set() for _ in range(A+1)]
for x in B:
    gp[x[0]].add(x[1])
    gp[x[1]].add(x[0])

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

bfs(1)
# print(color)
cnt0=0
cnt1=0
for x in color:
    if x[1]==0:
        cnt0+=1
    else:
        cnt1+=1

edges =len(B)
print(cnt0*cnt1-edges)