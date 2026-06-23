def get_cnt(n1, n2, k):
        if n1 < n2:
            n1, n2 = n2, n1
        if n1 == n2:
            return 0
             
        c1 = get_cnt(n1//k, n2, k) + 1
        # c2 = get_cnt(n1, n2//k, k) + 1
        c3 = abs(n2 - n1)
        return min(c1, c3)

t = int(input())
while t:
    a, b, x = list(map(int, input().split()))
    print(get_cnt(a, b, x))
    t -= 1