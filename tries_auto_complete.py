nm = [6,3]
dic = ['bbd','cbbdec','eaedbcdd','bbddc','ccced','ed','aacdbac','dbaae','a','bddedee','abbbdee','dcddceb','aede','c']#['abcd','aecd','abaa','abef','acdcc','acbcc']
w = [35,8,54,12,21,46,27,19,66,76,32,58,69,36]
pref = ['a','eaedbcd','eaedb','cbb','ccced','cbbd','a','ccce']#['ab','abc','a','d']
flag = False
# pairs = list(zip(dic,w))
#
# ans =set(['abcd','abaa','abef'])
# dic = sorted(dic,key = lambda x:x[1],reverse=False)
# ans_t =[]
# for x in dic:
#     if x in ans:
#         ans_t.append(x)
# print(dic)

class Node:
    def __init__(self,data):
        self.data = data
        self.children = [None for _ in range(0,26)]
        self.isend =False
        self.nchild = 0

def insert_data_tries(word,root):
    curr = root
    for x in word:
        idx = ord(x) - ord('a')
        if curr.children[idx]==None:
            curr.children[idx] = Node(x)
            curr.nchild+=1

        curr = curr.children[idx]
    curr.isend=True

def search(root):
    if root.nchild==0:
        return [root.data]

    ans =[]
    # if root.isend:
    #     ans.append()
    cnt = 0
    for n in root.children:
        if n==None:
            continue
        an = search(n)
        if root.isend and cnt==0:
            an.append("")
            cnt=1
        # print(an)
        ans.extend(list(map(lambda x: root.data+x,an)))

    return ans



root = Node("")
for word in dic:
    insert_data_tries(word,root)

word = pref[4]
curr= root
for x in word:
    idx = ord(x)-ord('a')
    curr = curr.children[idx]

    if curr == None :
        print(-1)
        exit(0)
    if curr.nchild==0:
        print(word)
        exit(0)

# if flag:
#     print(-1)
#     exit(0)

res = search(curr)

pairs = list(zip(dic,w))
ans =set(list(map(lambda x:word[0:-1]+x,res)))
dic = sorted(pairs,key = lambda x:x[1],reverse=True)
dic1 = [x[0] for x in dic]
ans_t =[]
for x in dic1:
    if x in ans:
        ans_t.append(x)
print(ans_t)


# res = search(curr)
# ans = list(map(lambda x:word[0:-1]+x,res))
# print(ans)