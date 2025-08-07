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

    left_partition_size = (n + m + 1) // 2  # Left part should have this many elements

    low, high = 0, n  # Binary search on smaller array
    while low <= high:
        partitionA = (low + high) // 2  # Partition index in A
        partitionB = left_partition_size - partitionA  # Partition index in B

        # Find elements around partitions
        maxLeftA = float('-inf') if partitionA == 0 else A[partitionA - 1]
        minRightA = float('inf') if partitionA == n else A[partitionA]

        maxLeftB = float('-inf') if partitionB == 0 else B[partitionB - 1]
        minRightB = float('inf') if partitionB == m else B[partitionB]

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

A = [ -43, -25, -18, -15, -10, 9, 39, 40 ]
B = [ -26 ]
print(findMedianSortedArrays(A, B))