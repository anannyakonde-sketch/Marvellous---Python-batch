def factor(no):
    sum = 0
    for i in range(1,no,1):
        if ((no % i) == 0):
            sum = sum + i

    return sum

    
def main():
    no = int(input("enter number: "))
    ans = factor(no)
    print("the addition of factors of the number is: ",ans)

if __name__ == "__main__":
    main()