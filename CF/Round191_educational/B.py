import math
t = int(input())
while t:
    n = int(input())
    
    ans = []
    a1 = [i for i in range(1, n + 1)]
    a2 = [i for i in range(1, n + 1)]
    a3 = [i for i in range(2, n +1)] + [1]
    a4 = [i for i in range(1, n + 1)]
    ans = (a1 + a2 + a3 + a4)
    print(*ans)
    

    t -= 1