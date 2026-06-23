t = int(input())
while t:
    n, k = list(map(int, input().split()))
    nums = list(map(int, input().split()))
    
    mp = {}
    for num in nums:
        if num in mp:
            mp[num] += 1
        else:
            mp[num] = 1

    dist = sorted(mp.keys())
    c = len(dist)    
    win = [False] * c
        
    smallest_false = float('inf')
        
    for r in range(c - 1, -1, -1):
        val = dist[r]
        freq = mp[val]
            
        if smallest_false - val <= k:
            win[r] = True
        else:
            win[r] = (freq % 2 == 0)
                
        if not win[r]:
            smallest_false = val
                
    if any(win):
       print("YES")
    else:
        print("NO")
            
    t -= 1