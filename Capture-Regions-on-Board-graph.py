A = [
    ['X', 'X', 'X', 'X'],
    ['X', 'O', 'O', 'X'],
    ['X', 'X', 'O', 'X'],
    ['X', 'O', 'X', 'X']
]
# A = [ "XOXXXXOOXX",
#       "XOOOOXOOXX",
#       "OXXOOXXXOO",
#       "OXOXOOOXXO",
#       "OXOOXXOOXX",
#       "OXXXOXXOXO",
#       "OOXXXXOXOO" ]

n = len(A)
m = len(A[0])

visited =set()
def DFS(so):
    nodes.append(so)

    x = [1,-1,0,0]
    y = [0,0,1,-1]
    if so[0]==n-1 or so[1]==m-1 or so[0]==0 or so[1]==0:
        ans =True
    else:
        ans=False

    for i,j in zip(x,y):
        k = so[0] + i
        l = so[1]+j
        if k>=0 and l>=0 and k<n and l<m and A[k][l]=='O' and (k,l) not in visited:
            visited.add((k, l))
            temp = DFS((k,l))
            if temp:
                ans=True

    return ans

ans_n={'O':[],'X':[]}
for i in range(0,n):
    for j in range(0,m):
        nodes = []
        if A[i][j]=='O' and (i,j) not in visited:
            visited.add((i,j))
            if DFS((i,j)):
                ans_n['O'].extend(nodes)
            else:
                ans_n['X'].extend(nodes)

print(ans_n)

for x in ans_n['X']:
    A[x[0]][x[1]]='X'

print(A)
