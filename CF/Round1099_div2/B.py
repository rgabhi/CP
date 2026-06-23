t = int(input())
while t:
    n = int(input())
    nums = list(map(int, input().split()))
    ans = []
    diff = 0
    largest = nums[0]
    for i in range(1, n):
        if nums[i] <  largest:
            diff = max(diff, largest - nums[i])
        else:
            largest = nums[i]
    
    if diff == 0:
        print("YES")
        t -= 1
        continue

    add = [False] * n
    largest = nums[0]
    for i in range(n):
        if nums[i] < largest:
            add[i] = True
        else:
            largest = nums[i]
    
    flag = "YES"
    for i in range(1, n):
        prev = nums[i-1] + (diff if add[i-1] else 0)
        curr = nums[i] + (diff if add[i] else 0)
        
        if prev > curr:
            if not add[i]:
                add[i] = True
                curr += diff
            
            if prev > curr:
                flag = "NO"
                break
    print(flag)
        
            
    t-=1


