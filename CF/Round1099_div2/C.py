t = int(input())
while t:
    n = int(input())
    nums = list(map(int, input().split()))
    visit_cnt = {}
    tot_cost = {}
    
    for num in nums:
        curr_path = {}
        steps = 0
        curr = num

        while True:
            if curr in curr_path:
                break
                
            curr_path[curr] = steps

            if curr % 2 == 0:
                curr = curr // 2
            else:
                curr += 1
            
            steps += 1
        
        for (node, node_steps) in curr_path.items():
            visit_cnt[node] = visit_cnt.get(node, 0) + 1
            tot_cost[node] = tot_cost.get(node, 0) + node_steps

    min_ops = float('inf')
    for node in visit_cnt:
        if visit_cnt[node] == n:
            if tot_cost[node] < min_ops:
                min_ops = tot_cost[node]
                
    print(min_ops)
    t -= 1