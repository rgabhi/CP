t = int(input())
while t:
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    swaps = 0
    possible = True
    st =  set()
    target_idx = []
    for i in range(n):
        idx = -1
        for j in range(n):
            if j not in st and b[j] >= a[i]:
                idx = j
                break
        if idx == -1:
            possible = False
            break

        st.add(idx)
        target_idx.append(j)
    
    if not possible:
        print("-1")
    else:
        for i in range(n):
            for j in range(i+1, n):
                if target_idx[j] < target_idx[i]:
                    swaps += 1
        print(swaps)

    t -= 1