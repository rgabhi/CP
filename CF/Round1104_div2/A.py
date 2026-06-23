t = int(input())
while t:
    n = int(input())
    nums = list(map(int, input().split()))
    curr = nums[0]
    for i in range(1, n):
        if nums[i] > nums[i - 1]:
            nums[i] = nums[i - 1]
        curr += nums[i]
    print(curr)
    t -= 1