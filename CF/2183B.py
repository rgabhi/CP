def main():

    # key: max possible mex is k - 1 
    t = int(input())
    while t > 0:
        ln = list(map(int, input().split()))
        n, k = ln[0], ln[1]
        arr = list(map(int, input().split()))
        b = [0]*(n + 2)
        for i in range(n):
            curr = min(arr[i], n + 1)
            b[curr] += 1
        mex = 0
        while mex <= n + 1 and b[mex] > 0:
            mex += 1
        ans = min(mex, k - 1)
        print(ans)
        t -= 1
if __name__ == "__main__":
    main()