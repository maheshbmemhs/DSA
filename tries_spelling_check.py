A = [ "hat", "cat", "rat" ]
B = [ "cat", "ball" ]

class Node:
    def __init__(self,data):
        self.data = data
        self.children = [None for _ in range(0,26)]
        self.isend =False

def insert_data_tries(word,root):
    curr = root
    for x in word:
        idx = ord(x) - ord('a')
        if curr.children[idx]==None:
            curr.children[idx] = Node(x)

        curr = curr.children[idx]
    curr.isend=True

def search(word,root):
    curr = root
    for x in word:
        idx = ord(x) - ord('a')
        if curr.children[idx]==None:
            return 0

        curr = curr.children[idx]

    if curr.isend:
        return 1
    return 0

root = Node("")
for word in A:
    insert_data_tries(word,root)

ans =[]
for word in B:
    ans.append(search(word, root))

print(ans)



