def largestRectangleArea(A):
    stl = []
    str1 = []
    ansl = []
    ansr = []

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

    ans = float('-inf')
    for i in range(len(ansl)):
        ans = max(ans, (ansr[len(ansr)-i-1] - ansl[i] - 1) * A[i])

    return ans

A = [2,1,5,6,2,3]
print(largestRectangleArea(A))