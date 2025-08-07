A = [88,2,46,66,89,-79,36,72,30,60,89,23,60,26,-43,-14,20,92,-48,45,84,-22,65,-57,7]
ps = []
hs = {}
for i in range(len(A)):
    if i == 0:
        ps.append(A[i])
    else:
        ps.append(ps[i - 1] + A[i])

print(ps)
for i in range(len(A)):
    if ps[i] == 0:
        print(1)
        exit(0)

    if hs.get(ps[i], None) == None:
        hs[ps[i]] = 0
    else:
        print(1)
        exit(0)

print(0)
