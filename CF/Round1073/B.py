t = int(input())
while(t > 0):
    n = int(input())
    arr = list(map(int, input().split()))
    arr.sort()
    pre = [0]*n
    curr_mex = 0
    for i in range(n):
        if arr[i] ==  curr_mex:
            curr_mex+= 1
        pre[i] = curr_mex
    
    suf = [0]*n
    seen = set()
    curr_mex = 0
    for i in range(n - 1, -1, -1):
        seen.add(arr[i])
        while curr_mex in seen:
            curr_mex += 1
        suf[i] = curr_mex
    is_possible = True
    for i in range(n - 1):
        if pre[i] == suf[i + 1]:
            is_possible = False
            break
    if is_possible:
        print("YES")
    else:
        print("NO")
    t-=1