hm = {}
A = 'docp'
B = 'aoapeooeoapcpaocecddoocdcqqapeapccc'

for i in range(len(A)):
    if hm.get(A[i], None) != None:
        hm[A[i]] += 1
    else:
        hm[A[i]] = 1

s = 0
e = len(A) - 1
hmb = {}
cnt = 0
while e < len(B):
    if s == 0:
        for i in range(len(A)):
            if hmb.get(B[i], None) != None:
                hmb[B[i]] += 1
            else:
                hmb[B[i]] = 1
    else:
        hmb[B[s - 1]] -= 1
        if hmb.get(B[e], None) != None:
            hmb[B[e]] += 1
        else:
            hmb[B[e]] = 1

    flag=True
    for ak in hm.keys():
        if hm[ak] != hmb.get(ak, 0):
            flag=False
            break
    if flag:
        cnt += 1

    s += 1
    e += 1
print(cnt)