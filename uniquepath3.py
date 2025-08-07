import copy
# A = [   [1, 0, 0, 0],
#         [0, 0, 0, 0],
#         [0, 0, 2, -1],   ]

A = [   [0, 1],
        [2, 0]    ]

N = len(A)
M = len(A[0])
cnt_0s = 0
start_pos = []
hs=set()

for i in range(N):
    for j in range(M):
        if A[i][j]==0:
            cnt_0s+=1
        if A[i][j]==1:
            start_pos.append(i)
            start_pos.append(j)

def pathf(i,j,hs):
    if i<0 or j<0 or i>=N or j>=M:
        return 0
    if A[i][j] == -1:
        return 0
    if (i,j) in hs:
        return 0

    if A[i][j]==2:
        if len(hs)== (cnt_0s+1) :
            return 1
        return 0

    hs.add((i,j))

    ans1 = pathf(i+1,j,copy.deepcopy(hs))
    ans2 =pathf(i,j+1,copy.deepcopy(hs))
    ans3 =pathf(i-1,j,copy.deepcopy(hs))
    ans4 =pathf(i,j-1,copy.deepcopy(hs))

    return ans1+ans2+ans3+ans4


print(pathf(start_pos[0],start_pos[1],copy.deepcopy(hs)))