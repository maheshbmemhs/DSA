def findMedianSortedArrays(A, B):
    if len(A) > len(B):  # Ensure A is the smaller array
        A, B = B, A

    n, m = len(A), len(B)
    if n == 0:
        if m == 0:
            return 0
        if m % 2 != 0:
            return B[m // 2]
        else:
            return (B[m // 2] + B[m // 2 - 1]) / 2.0


    left_partition_index = (n + m - 1 ) // 2  # Left part should have this many elements
    # if (n + m) % 2 == 0:
    #     left_partition_index-=1


    low, high = -1, n-1  # Binary search on smaller array
    while low <= high:
        partitionA = (low + high) // 2  # Partition size in A
        partitionB = left_partition_index - partitionA-1  # Partition size in B

        # Find elements around partitions
        maxLeftA = float('-inf') if partitionA == -1 else A[partitionA]
        minRightA = float('inf') if partitionA == n-1  else A[partitionA+1]

        maxLeftB = float('-inf') if partitionB == -1 else B[partitionB]
        minRightB = float('inf') if partitionB == m-1  else B[partitionB+1]

        # If correct partitioning
        if maxLeftA <= minRightB and maxLeftB <= minRightA:
            # Odd total elements -> max of left part
            if (n + m) % 2 == 1:
                return max(maxLeftA, maxLeftB)
            # Even total elements -> avg of middle two
            return (max(maxLeftA, maxLeftB) + min(minRightA, minRightB)) / 2

        # Adjust binary search
        elif maxLeftA > minRightB:
            high = partitionA - 1  # Move left
        else:
            low = partitionA + 1  # Move right

# Example Usage:
# A = [1, 4]
# B = [2, 3,5,6,7]
# A = [ -43, -25, -18, -15, -10, 9, 39, 40 ]
# B = [ -2 ]

A = [ -50, -41, -40, -19, 5, 21, 28 ]
B = [ -50, -21, -10 ]
# -50,-50,-41,-40,-21,-19,-10,5,21,28
print(findMedianSortedArrays(A, B))  # Output: 7.0
