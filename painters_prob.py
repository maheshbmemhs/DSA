A = 3
B = 10
C = [185,186,938,558,655,461,441,234,902,681]

def check(mid):
    w = 1
    sum1 = 0
    for i in range(0, len(C)):
        if (sum1 + C[i]) <= mid:
            sum1 += C[i]
        else:
            sum1 = C[i]
            w += 1

        if w > A:
            return False

    return True


l = max(C)
r = sum(C)
ans = 0
while l <= r:
    mid = int(l + (r - l) / 2)  # same as (l+r)/2

    if check(mid):
        r = mid - 1
        ans = mid
    else:
        l = mid + 1

print( (ans * B) % 10000003)