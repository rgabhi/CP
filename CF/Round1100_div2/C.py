t = int(input())
while t:
    n = int(input())
    nums = list(map(int, input().split()))
    idx = []
    flip = 0
    for i in range(n-1, -1, -1):
        if flip == 1:
            curr = -nums[i]
        else:
            curr = nums[i]
        
        if curr > 0:
            idx.append(i + 1)
            flip = 1 - flip

    print(len(idx))
    print(*idx)    
    t-=1


