t = int(input())
while t:
    n = int(input())
    nums = list(map(int, input().split()))
    nums = [0] + nums
    
    dp = [[-float('inf'), -float('inf')] for _ in range(n + 2)]
    flip = [[0, 0] for _ in range(n + 2)]
    dp[n + 1][0] = 0
    dp[n + 1][1] = 0
    
    for i in range(n, 0, -1):
        dp[i][0] = dp[i+1][0] + nums[i]
        flip[i][0] = 0
        if nums[i] > 0:
            if dp[i+1][1] - nums[i] > dp[i][0]:
                dp[i][0] = dp[i+1][1] - nums[i]
                flip[i][0] = 1

        dp[i][1] = dp[i+1][1] - nums[i]
        flip[i][1] = 0
        if nums[i] < 0:
            if dp[i+1][0] + nums[i] > dp[i][1]:
                dp[i][1] = dp[i+1][0] + nums[i]
                flip[i][1] = 1
        
    ops = []
    curr = 0
    for i in range(1, n + 1):
        if flip[i][curr]:
            ops.append(i)
            curr = 1 - curr
                
    print(len(ops))
    if ops:
        print(*ops)
    else:
        print()

    t -= 1