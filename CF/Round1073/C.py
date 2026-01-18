t = int(input())
while(t > 0):
    n = int(input())
    ln = input()
    arr = []
    for i in range(n):
        if ln[i] == '0':
            arr.append(0)
        else:
            arr.append(1)
    req = sorted(arr)
    diff = 0
    ans = []
    for i in range(n):
        if arr[i] != req[i]:
            diff += 1
            ans.append(i + 1)
    if diff == 0:
        print("Bob")
    else:
        print("Alice")
        print(diff)
        for num in ans:
            print(num, end=" ")
    t-=1