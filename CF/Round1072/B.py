t = int(input())
while(t > 0):
    li = input().split(" ")
    li = [int(x) for x in li]
    s, k, m = li
    
    start = 0
    rem = m%k

    if k > s:
        start = s
    else:
        if (m//k)&1 == 0:
            start = s
        else:
            start = k
    print(max(0, start - rem))
    t-= 1
