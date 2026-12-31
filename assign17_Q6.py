def Pattern(no):
    for i in range(no,0,-1):
        print("*" * i)

def main():
    no = int(input("enter a number: "))
    ans = Pattern(no)
    print(ans)

if __name__ == "__main__":
    main()