hs = set()
A=[1, 1, 2, 2]
B=[1, 2, 1, 2]
for x, y in zip(A, B):
    hs.add((x, y))
cnt = 0

for i in range(len(A)):  # 1
    for j in range(len(A)):  # 2
        if i == j:
            continue

        if (A[i], B[j]) in hs and (A[j], B[i]) in hs and (A[i], B[j]) != (A[i], B[i]) and (A[j], B[i]) != (A[j], B[j]) and (A[i], B[j]) != (A[j], B[j]) and (A[j], B[i]) != (A[i], B[i]):
            cnt += 1

print(cnt/4)