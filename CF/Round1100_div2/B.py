t = int(input())
while t:
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    
    for i in range(n):
        if(a[i] > b[i]):
            a[i], b[i] = b[i], a[i]
    maxa = max(a)
    sumb = sum(b)
    print(maxa + sumb)
            
    t-=1


