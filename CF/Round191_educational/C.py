INF = float('inf')
t = int(input())
while t:
    n, k = list(map(int, input().split()))
    s = input()

    dp = [[(INF, INF) for i in range(k + 1)] for _ in range(n + 1)]
    dp[0][0] = (0, 0)

    for i in range(n):
        for j in range(k + 1):
            if dp[i][j][0] == INF:
                continue
            c = dp[i][j][0]
            b = dp[i][j][1]

            #del
            if j + 1 <= k:
                dp[i + 1][j + 1] = min(dp[i + 1][j + 1], (c, b))

            # keep
            nc = c
            nb = b
            if s[i] == '(':
                nb += 1
            else:
                if b > 0:
                    nc += 1
                    nb -= 1
                else:
                    nb = 0                
            dp[i + 1][j] = min(dp[i + 1][j], (nb, nc))
            
    best = (INF, INF)
    curr_j = -1
    dp_n = dp[n]

    for j in range(0, k + 1):
        if dp[n][j] < best:
            best = dp[n][j]
            curr_j = j
    output = []
    ans = []
    for i in range(n - 1, -1, -1):
        char = s[i]
        came_from_keep = False
        
        prev_state = dp[i][curr_j]
        if prev_state[0] != 1000000000:
            p_c, p_b = prev_state
            if char == '(':
                nc, nb = p_c, p_b + 1
            else:
                nc, nb = (p_c + 1, p_b - 1) if p_b > 0 else (p_c, 0)
                
            if (nc, nb) == dp[i + 1][curr_j]:
                came_from_keep = True
                
        if came_from_keep:
            ans.append('0')  # Kept
        else:
            ans.append('1')  # Deleted
            curr_j -= 1
            
    ans.reverse()
    output.append("".join(ans))



    t -= 1