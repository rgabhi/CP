t = int(input())
while t:
    n = int(input())
    nums = list(map(int, input().split()))
    
    print(max(nums) - min(nums) + 1)
    t -= 1