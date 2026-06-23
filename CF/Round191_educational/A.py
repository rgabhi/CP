import math
t = int(input())
while t:
    n, x, y, z = list(map(int, input().split()))
    time1 = math.ceil(n/(x+y))
    nn = n
    time2 = 0
    if x*z > nn:
        time2 = math.ceil(nn/x)
    else:
        time2 += z
        nn = nn - x*z
        time2 += math.ceil(nn/(x +( 10*y)))
    print(min(time1, time2))
    t -= 1