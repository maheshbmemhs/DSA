
A='10001010' #'10010'
B = [[2,5],[1,5],[2,5],[1,7],[2,8],[1,2],[2,5],[1,2],[1,1],[2,4],[1,4],[1,3]] #[[1,3],[1,3],[2,4],[2,2],[1,1],[2,3],[1,5],[1,5]]

hs = []
n = len(A)
A = list(A)
A = list(map(lambda x: int(x), A))
ans = []

for i in range(len(A)):
    if A[i] == 1:
        # hs.add(i + 1)
        hs.append(i+1)


def insertsort(hs, key):
    # hs.add(key)
    hs = list(hs)
    hs.append(key)
    i = len(hs) - 1
    j = i - 1
    for j in range(i - 1, -1, -1):
        if key < hs[j]:
            hs[j + 1] = hs[j]
        else:
            hs[j+1] = key
            break
        # hs[j] = key
    else:
        hs[0]=key

    return hs


for b in B:
    if b[0] == 1:
        if A[b[1] - 1] == 1:
            A[b[1] - 1] = 0
            hs.remove(b[1])
        else:
            A[b[1] - 1] = 1
            hs = insertsort(hs, key=b[1])
            # hs.add(b[1])
    else:
        hs1 = hs
        if len(hs1)==0:
            ans.append(-1)
            continue
        floor = float('inf')
        seal = float('inf')
        l = 0
        r = len(hs1) - 1
        while l <= r:
            mid = int((l + r) / 2)
            if hs1[mid] == b[1]:
                ans.append(hs1[mid])
                break
            elif b[1] > hs1[mid]:
                floor = hs1[mid]
                l = mid + 1
            else:
                seal = hs1[mid]
                r = mid - 1
        if hs1[mid] != b[1]:
            if abs(b[1]-floor)>abs(seal-b[1]):
                ans.append(seal)
            else:
                ans.append(floor)


print(ans)




# hs = {}
# n = len(A)
# A = list(A)
# A = list(map(lambda x: int(x),A))
# ans = []
# for i in range(len(A)):
#     if A[i] == 1:
#         hs[i+1] = 1
#
# for b in B:
#     if b[0] == 1:
#         if A[b[1] - 1] == 0:
#             A[b[1] - 1] = 1
#             hs[b[1]] = 1
#         else:
#             A[b[1] - 1] = 0
#             del hs[b[1]]
#
#     else:
#         i = b[1]-1
#         j = b[1] + 1
#         if hs.get(b[1], None) != None:
#             ans.append(b[1])
#             continue
#
#         while i > 0 or j <= n:
#             if i > 0 and hs.get(i, None) != None:
#                 ans.append(i)
#                 break
#             if j <= n and hs.get(j, None) != None:
#                 ans.append(j)
#                 break
#
#             i -= 1
#             j += 1
#
# print(ans)