A = 1
B = 2
C = 3

def gcd(B, C):
    if B == 0 or C == 0:
        return max[B, C]

    ans = min([B, C])
    while ans > 0:
        if B % ans == 0 and C % ans == 0:
            break
        ans -= 1

    return ans


l = min([B, C])
r = min([B, C]) * A
ans = 0
lcm = B * C / gcd(B, C)

while l <= r:
    mid = int((l + r) / 2)

    n_mul = mid // B + mid // C - mid // lcm  # number of multiples of B or C till mid

    if n_mul < A:
        l = mid + 1
    elif n_mul > A:
        r = mid - 1
    else:
        ans = mid
        r = mid - 1

print(ans )
