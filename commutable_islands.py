#### Minimum Spanning Tree, Kruskal algo

A = 4
B = [[1, 2, 1],
     [2, 3, 4],
     [1, 4, 3],
     [4, 3, 2],
     [1, 3, 10]]

B = sorted(B,key = lambda x:x[2])

parent = [i for i in range(A+1)]

def findroot_opt(x):
    if x==parent[x]:
        return x

    root = findroot_opt(parent[x])
    parent[x] = root

    return root

def union(x,y):
    root_x = findroot_opt(x)
    root_y = findroot_opt(y)
    if root_x != root_y:
        parent[root_x] = parent[root_y]
        return True

    return False

cost=0
for x in B:
    if union(x[0],x[1]):
        cost+=x[2]

print(cost)