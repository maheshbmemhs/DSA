class Node:
    def __init__(self,data):
        self.data = data
        self.children = [None,None]
        self.isend =False

def solve(A):
    pfx = []



    for i in range(0, len(A)):
        if i == 0:
            pfx.append(A[0])
        else:
            pfx.append(pfx[i - 1] ^ A[i])

    hm = {}
    for i in range(0, len(A)):
        if hm.get(pfx[i])!=None:
            hm[pfx[i]].append(i)
        else:
            hm[pfx[i]] = [i]

    def insert_data_tries(num, root):
        curr = root

        for i in range(31, -1, -1):
            idx = (num >> i) & 1
            if curr.children[idx] == None:
                curr.children[idx] = Node(idx)

            curr = curr.children[idx]
        curr.isend = True

    def search(root, num):
        temp_j = 0
        curr = root
        xor = 0

        for i in range(31, -1, -1):

            if num >> i & 1 == 0:
                if curr.children[1] != None:
                    xor = xor | 1 << i
                    curr = curr.children[1]
                    temp_j = temp_j | 1 << i
                else:
                    curr = curr.children[0]
            else:
                if curr.children[0] != None:
                    xor = xor | 1 << i
                    curr = curr.children[0]
                else:
                    curr = curr.children[1]
                    temp_j = temp_j | 1 << i

        return xor, temp_j

    root = Node('')
    ans = 0
    temp_i = 0
    temp_j = 0
    temp_j_ans = 0
    for i, a in enumerate(pfx):
        insert_data_tries(a, root)

    for i, a in enumerate(pfx):
        xor, temp_j = search(root, a)
        temp_j = hm[temp_j]
        ti = 0
        while len(temp_j)>ti and temp_j[ti]<i:
            ti+=1
        if len(temp_j) <= ti:
            continue
        temp_j = temp_j[ti]

        if temp_j<i:
            continue
        if ans < xor:
            ans = xor
            temp_i = i+1
            temp_j_ans = temp_j
        elif ans == xor:
            if abs(temp_j-i)<abs(temp_j_ans-temp_i):
                temp_j_ans = temp_j
                temp_i = i+1

    ans_j = temp_j_ans
    # for i, x in enumerate(pfx):
    #     if x == temp_j_ans:
    #         ans_j = i

    for i, x in enumerate(pfx):
        if ans < x:
            ans = x
            ans_j = i
            temp_i = 0

    return [temp_i+1, ans_j+1]


A= [37,24,17,26,37,10,15,35,7,33]

print(solve(A))