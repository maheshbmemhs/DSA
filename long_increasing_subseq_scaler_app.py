A =  [1, 2, 1, 5,6]
lis1 = [1,2,1,3,4]

n = len(A)
lis =[0 for _ in range(n)]

for i in range(n):
    max1 = 0
    for j in range(i):
        if A[i]>A[j]:
            max1 = max(max1,lis[j])
    lis[i]=max1+1


print(max(lis))