def solve(A):
    stl = []
    str1 = []
    ansl = []
    ansr = []

    ### minimum
    for i in range(len(A)):
        if i == 0:
            stl.append(i)
            ansl.append(-1)
            continue

        while len(stl) != 0 and A[stl[-1]] >= A[i]:
            stl.pop()

        if len(stl) != 0:
            ansl.append(stl[-1])
        else:
            ansl.append(-1)

        stl.append(i)

    for i in range(len(A) - 1, -1, -1):
        if i == len(A) - 1:
            str1.append(i)
            ansr.append(len(A))
            continue

        while len(str1) != 0 and A[str1[-1]] >= A[i]:
            str1.pop()

        if len(str1) != 0:
            ansr.append(str1[-1])
        else:
            ansr.append(len(A))

        str1.append(i)

    ans_min = 0
    for i in range(len(A)):
        ans_min += (i - ansl[i]) * (ansr[len(A) - i - 1] - i) * A[i]

    ### max

    stl = []
    str1 = []
    ansl = []
    ansr = []

    for i in range(len(A)):
        if i == 0:
            stl.append(i)
            ansl.append(-1)
            continue

        while len(stl) != 0 and A[stl[-1]] <= A[i]:
            stl.pop()

        if len(stl) != 0:
            ansl.append(stl[-1])
        else:
            ansl.append(-1)

        stl.append(i)

    for i in range(len(A) - 1, -1, -1):
        if i == len(A) - 1:
            str1.append(i)
            ansr.append(len(A))
            continue

        while len(str1) != 0 and A[str1[-1]] <= A[i]:
            str1.pop()

        if len(str1) != 0:
            ansr.append(str1[-1])
        else:
            ansr.append(len(A))

        str1.append(i)

    ans_max = 0
    for i in range(len(A)):
        ans_max += (i - ansl[i]) * (ansr[len(A) - i - 1] - i) * A[i]

    return ans_max - ans_min

A = [4, 7, 3, 8]
print(solve(A))