t = int(input())
while t:
    n = int(input())
    ans = 0
    nums = list(map(int, input().split()))
    a =  min(nums)
    b = max(nums)
    med = (a + b)//2
    ans = max(med - a, b - med)
    print(ans)

    
    t -= 1