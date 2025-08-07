import copy
A=1
ans = []
hs_c = set()
hs_d = set()
hs_ad = set()
temp_ans=[]
i=0
def nqueens(i,hs_c,hs_d,hs_ad,temp_ans):
    if i==A:
        ans.append(temp_ans)
        return

    for j in range(0,A):
        if j not in hs_c and i+j not in hs_ad and i-j not in hs_d:
            temp_ans.append((i,j))
            hs_c.add(j)
            hs_d.add(i-j)
            hs_ad.add(i+j)
            nqueens(i+1, copy.deepcopy(hs_c), copy.deepcopy(hs_d), copy.deepcopy(hs_ad), copy.deepcopy(temp_ans))
            temp_ans.remove((i, j))
            hs_c.remove(j)
            hs_d.remove(i - j)
            hs_ad.remove(i + j)

nqueens(i,copy.deepcopy(hs_c),copy.deepcopy(hs_d),copy.deepcopy(hs_ad),copy.deepcopy(temp_ans))
print(ans)

ansf=[]
for k in range(len(ans)):
    temp_ans=[]
    for i in range(0,A):
        row_ans = ""
        for j in range(0,A):
            if (i,j) in ans[k]:
                row_ans+="Q"
            else:
                row_ans += "."
        temp_ans.append(row_ans)
    ansf.append(temp_ans)

print(ansf)
