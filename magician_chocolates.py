import heapq
def nchoc(A, B):
    mylist = [-x for x in B]

    heapq.heapify(mylist)
    ans = 0
    for _ in range(A):
        max1 = heapq.heappop(mylist)
        max1 = -max1
        ans =(ans+max1)%(10 ** 9 + 7)
        heapq.heappush(mylist, -1 * (max1 // 2))

    return ans % (10 ** 9 + 7)

A = 10
B = [2147483647,2000000014,2147483647]
print(nchoc(A, B))