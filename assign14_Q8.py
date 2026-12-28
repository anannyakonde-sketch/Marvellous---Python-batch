addition = lambda A,B : A+ B

def main():
    A = int(input("enter first number: "))
    B = int(input("enter second number: "))
    ans = addition(A,B)
    print("the addition is: ",ans)

if __name__ == "__main__":
    main()