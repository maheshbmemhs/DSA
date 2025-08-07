# A=[[16,5,54,55,36,82,61,77,66,61],
#    [31,30,36,70,9,37,1,11,68,14]]

A = [[31,83,65,30,15],
     [66,89,0,43,15]]

temp = []
for i in range(0, len(A[0])):
    temp.append(max(A[0][i], A[1][i]))

n=len(temp)
hm={}
def recurr(x):
    if x>n:
        return 0
    sum1 =0
    if hm.get(x,None)!=None:
        return hm[x]

    for i in range(x+2,n):
        sum1=max(recurr(i),sum1)

    hm[x]=temp[x]+sum1
    return temp[x]+sum1
if len(A[0])>1:
    print( max(recurr(0),recurr(1)))
else:
    print( recurr(0))



