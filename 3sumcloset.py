
A=[-5,1,4,-7,10,-7,0,7,3,0,-2,-5,-3,-6,4,-7,-8,0,4,9,4,1,-8,-6,-6,0,-9,5,3,-9,-5,-9,6,3,8,-10,1,-2,2,1,-9,2,-3,9,9,-10,0,-9,-2,7,0,-4,-3,1,6,-3]
B=-1

A = sorted(A)
ans = float('inf')
result = None
for i in range(len(A)):
    a = i
    b = i + 1
    c = len(A) - 1
    while b < c:
        temp = A[a] + A[b] + A[c]
        temp_ans = abs(temp - B)
        if ans > temp_ans:
            ans = temp_ans
            result = temp

        if temp < B:
            b += 1
        elif temp > B:
            c -= 1
        else:
            print( result)

print(result)
