st = []
A='cddfeffe'
for x in A:
    if len(st) == 0:
        st.append(x)

    if st[-1] == x:
        st.pop()
    else:
        st.append(x)

ans = "".join(st)

print(ans)