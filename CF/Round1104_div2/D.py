
t = int(input())
while t:
    n = int(input())
    s = input().strip()

    cnt = [1, 0, 0]  
    pref = 0
    cnt0 = 0
    ans = 0

    for c in s:
        if c == '0':
            pref = (pref + 1) % 3
        else:
            pref = (pref + 2) % 3
        cnt0 += cnt[pref]
        cnt[pref] += 1

    ans = (n*(n + 1)//2) - cnt0

    i = 0
    while i < n:
        j = i
        while (j + 1 < n) and (s[j] != s[j + 1]):
            j += 1
        odd_len = j - i + 1
        ans -= (odd_len//2)*((odd_len - 1)//2)
        i = j + 1
    print(ans)
    t -= 1