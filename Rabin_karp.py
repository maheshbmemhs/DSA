
A = "acbac"
B = "ac"
n = len(B)

s = 0
e = n - 1
hvc = 0
hv = 0
cnt = 0
for i in range(len(B)):
    hvc += ord(B[i]) * 26 ** (n - i - 1)

while e < len(A):
    if s == 0:
        for i in range(len(B)):
            hv += ord(A[i]) * 26 ** (n - i - 1)
    else:
        hv = hv * 26 + ord(A[e]) - ord(A[s - 1]) * 26 ** n

    if hv == hvc:
        cnt += 1

    s += 1
    e += 1

print(cnt)