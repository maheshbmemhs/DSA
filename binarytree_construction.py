
A=[2, 1, 3]
B=[2, 3, 1]

class TreeNode:
	def __init__(self, x):
		self.val = x
		self.left = None
		self.right = None

hm = {}
for i in range(len(A)):
    hm[A[i]] = i


def tree(inL, inR, posL, posR):
    root = TreeNode(B[posR])
    if posL > posR:
        return None

    key = B[posR]
    i = hm[key]
    num = inR - i
    root.right = tree(i + 1, inR, posR - num, posR - 1)
    root.left = tree(inL, i - 1, posL, posR - num - 1)

    return root


tree(0, len(A) - 1, 0, len(B) - 1)