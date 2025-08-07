A =  [9,3,5,6,6,2,8,2,2,6,3,8,7,2,5,3,4,3,3] #[6, 10, 12] #
B = [22,17,19,46,48,27,22,39,20,13,18,50,36,45,4,12,23,34,24] #[10, 20, 30] #
C = 513# 50 #

w = B
v = A
n=len(A)
dp = {}
def maxval(n,w1):
    if n==0 or w1==0:
        return 0
    if dp.get((n,w1),None)!=None:
        return dp[(n,w1)]
    if w1>=w[n-1]:
        ans = max(v[n-1]+maxval(n-1,w1-w[n-1]),maxval(n - 1, w1))
    else:
        ans = maxval(n - 1, w1)

    dp[(n, w1)] = ans
    return ans

# def maxval(n,w1):
#     if w1<0:
#         return float('-inf')
#
#     if n==0 or w1==0:
#         return 0
#
#
#     ans = max(v[n-1]+maxval(n-1,w1-w[n-1]),maxval(n - 1, w1))
#
#     return ans

print(maxval(n,C))