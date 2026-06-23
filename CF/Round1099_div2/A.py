t = int(input())
while t:
    n = int(input())
    s = n - 1
    if s < 1: 
        s = 1 
    ans = [s + i for i in range(n)]
    print(*ans)
    t -= 1