t = int(input())
while t:
    n, k = list(map(int, input().split()))
    s = list(input())
    flag = 'yes'
    rem = [0]*k
    for i in range(n):
        if s[i] == '1':
            rem[i%k] += 1
    for cnt in rem:
        if cnt%2 != 0:
            flag = 'no'
            break
    print(flag)
    t -= 1