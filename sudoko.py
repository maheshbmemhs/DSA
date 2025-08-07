import copy

A = [['5', '3', '.', '.', '7', '.', '.', '.', '.'],
     ['6', '.', '.', '1', '9', '5', '.', '.', '.'],
     ['1', '9', '8', '.', '.', '.', '.', '6', '.'],
     ['8', '.', '.', '.', '6', '.', '.', '.', '3'],
     ['4', '.', '.', '8', '.', '3', '.', '.', '1'],
     ['7', '.', '.', '.', '2', '.', '.', '.', '6'],
     ['.', '6', '.', '.', '.', '.', '2', '8', '.'],
     ['.', '.', '.', '4', '1', '9', '.', '.', '5'],
     ['.', '.', '.', '.', '8', '.', '.', '7', '9']]

# A = [ "53..7....",
#       "6..195...",
#       ".98....6.",
#       "8...6...3",
#       "4..8.3..1",
#       "7...2...6",
#       ".6....28.",
#       "...419..5",
#       "....8..79" ]
N=9
ans=[]
def solver(A,i,j,hs_rows,hs_cols,hs_cube):
     if i==N:
          ans.append(copy.deepcopy(A))
          return
     if j==N:
          solver(A, i+1, 0, copy.deepcopy(hs_rows), copy.deepcopy(hs_cols), copy.deepcopy(hs_cube))
          return


     if A[i][j]!=".":
          solver(A, i, j+1, copy.deepcopy(hs_rows), copy.deepcopy(hs_cols), copy.deepcopy(hs_cube))
          return

     str_row = i-i%3
     str_col = j-j%3
     for k in range(1,10):
          if str(k) not in hs_rows[i] and str(k) not in hs_cols[j] and str(k) not in hs_cube[str_row+str_col//3]:
               A[i][j]=str(k)
               hs_rows[i].add(A[i][j])
               hs_cols[j].add(A[i][j])
               hs_cube[str_row+str_col//3].add(A[i][j])
               solver(A, i, j + 1, copy.deepcopy(hs_rows), copy.deepcopy(hs_cols), copy.deepcopy(hs_cube))
               hs_rows[i].remove(A[i][j])
               hs_cols[j].remove(A[i][j])
               hs_cube[str_row+str_col//3].remove(A[i][j])
               A[i][j] = "."


hs_rows=[]
hs_cols=[]
hs_cube =[]
for i in range(0,N):
     temp = set()
     temp2=set()
     for j in range(0,N):
          if A[i][j]!='.':
               temp.add(A[i][j])
          if A[j][i]!='.':
               temp2.add(A[j][i])

     hs_rows.append(temp)
     hs_cols.append(temp2)

for index in range(0,N):
     row_i = (index//3)*3
     col_j = (index-row_i)*3
     temp = set()
     for i in range(row_i,row_i+3):
          for j in range(col_j,col_j+3):
               if A[i][j]!='.':
                    temp.add(A[i][j])
     hs_cube.append(temp)

# print(hs_cube)
i=0
j=0
solver(A,i,j,copy.deepcopy(hs_rows),copy.deepcopy(hs_cols),copy.deepcopy(hs_cube))
print(ans)
