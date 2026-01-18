t = int(input())
while(t > 0):
    n = int(input())
    arr = list(map(int, input().split()))

    for i in range(n):
        if i & 1:
            arr[i] = (arr[i], 'r')
        else:
            arr[i] = (arr[i], 'b')
    
    arr.sort(key=lambda x : x[0])
    is_possible = True
    for i in range(1, n):
        if arr[i][1] == arr[i - 1][1]:
            is_possible = False
            break
    if is_possible:
        print("YES")
    else:
        print("NO")

    t-=1
