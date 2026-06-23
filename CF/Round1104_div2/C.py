t = int(input())
while t:
    n = int(input())
    a = list(map(int, input().split()))
    i = 0
    while i < n - 1:
        if a[i] <= a[i + 1]:
            i += 1
        else:
            a[i + 1], a[i] = a[i], a[i + 1]
            a[i + 1] += a[i]
            i += 1
    print(a[n-1])  
    
    t -= 1