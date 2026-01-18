
class Solve:
    def __init__(self, n, k):
        self.n = n
        self.k = k
        self.dp = {}

    def find(self, num):
        if num == self.k:
            return 0
        if num < self.k:
            return float('inf')
        if num in self.dp:
            return self.dp[num]
        l = self.find(num//2)
        r = self.find((num + 1)//2)
        self.dp[num] = 1 + min(l, r)
        return self.dp[num]
        

def main():
    t = int(input())
    ans = -1
    for _ in range(t):
        li = input().split(" ")
        li = [int(x) for x in li]
        n, k = li
        solve = Solve(n, k)
        val = solve.find(n)
        if val == float('inf'):
            print("-1")
        else:
            print(val)

if __name__ == "__main__":
    main()