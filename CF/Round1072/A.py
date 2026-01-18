t = int(input())
while(t > 0):
    n = int(input())
    if n in (2, 3):
        print(n)
    else:
        print(n%2)
    t-=1
