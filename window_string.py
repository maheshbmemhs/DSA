from charset_normalizer.utils import any_specified_encoding

A = 'z3OyxTp7j3usoz2l0zmr8tJCocoNUvL1cVTWuroYKTluh60TsRvR8jNjiStkt2FNRxPtUn4ZTWSeqgClbFyPWqUHTaSRC5cY5JPVAW25IGusbMaRYmPWUOswP0QnU1BFYldSoDEV59efpkUXI6BQ6vnTAB4'
B = 'm' #"ABC"
#8oHqXoQYWWll8Pumov89wXDe0Qx6bEjsNJQAQ0A6K21Z0BrmM96FWEdRG69M9CYtdBOrDjzVGPf83UdP3kc4gK0uHVKcPN4HPdccm9Qd2VfmmOwYCYeva6BSG6NGqTt1aQw9BbkNsgAjvYzkVJPOYCnz7U4hBeGpcJkrnlTgNIGnluj6L6zPqKo5Ui75tC0jMojhEAlyFqDs7WMCG3dmSyVoan5tXI5uq1IxhAYZvR
hma = {}
hmb = {}

for i in range(len(B)):
    if hmb.get(B[i], None) != None:
        hmb[B[i]] += 1
    else:
        hmb[B[i]] = 1

for i in range(len(A)):
    hma[A[i]] = 0

s = 0
e = 0
anse=0
anss=0
cnt = 0
ans_cnt = float('inf')
ans = ""



while e < len(A) :

    hma[A[e]] += 1
    if hma.get(A[e]) <= hmb.get(A[e], float('-inf')):
        cnt += 1
        # e += 1

    if cnt==len(B):


        while s <= e:
            hma[A[s]] -= 1
            if hma.get(A[s], 0) < hmb.get(A[s],float('-inf')):

                cnt -= 1
                s += 1

                if ans_cnt > (e - s + 1):
                    ans_cnt = e - s + 1
                    anse = e
                    anss = s-1

                break

            s += 1
    e+=1

if s==0 and e==len(A) and cnt<len(A):
    ans=""
else:
    ans = A[anss:anse+1]

print(ans)