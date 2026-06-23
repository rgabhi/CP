def main():
    t = int(input())
    while t > 0:
        n = int(input())
        li =  input().strip()
        if li[0] == '0' and li[-1] == '0':
            print("BOB")
        else:
            print("ALICE")
        t-=1
        

if __name__ == "__main__":
    main()