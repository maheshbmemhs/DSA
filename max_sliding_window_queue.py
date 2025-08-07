from collections import deque
def slidingMaximum(A, B):
    s = 1
    e = s + B - 1
    dq = deque()
    # dq.append(A[0])
    for i in range(0, B):
        while len(dq) != 0 and A[i] >= dq[-1]:
            dq.pop()
        dq.append(A[i])

    n = len(A)
    ans = []
    ans.append(dq[0])

    while e < n:
        if A[s - 1] == dq[0]:
            dq.popleft()

        while len(dq) != 0 and A[e] > dq[-1]:
            dq.pop()

        dq.append(A[e])
        ans.append(dq[0])
        s += 1
        e += 1

    return ans
A = [268,202,139,744,502,582,94,81,117,258,506,461,531,768,827,128,592,571,559,374,910,610,561,489,647,246,355,313,158,922,557,36,430,983,913,303,765,945,167,340,869,869,609,809,529,715,34,13,657,407,684,801,129,952,159,250,546,508,540,948,429,174]
B = 6
print(slidingMaximum(A, B))