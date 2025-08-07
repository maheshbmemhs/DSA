def sqrt(A):
    l = 1
    r = A
    if A == 0:
        return 0

    while l < r:
        mid = int((l + r) / 2)
        mid2 = mid * mid
        if mid2 == A or mid ==1:
            return mid
        elif mid2 > A:
            r = mid
        elif mid2 < A:
            l = mid

    return l

print(sqrt(5))