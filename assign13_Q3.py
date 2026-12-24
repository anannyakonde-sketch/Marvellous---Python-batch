def factor():
    no = int(input("enter a number :"))
    sum = 0
    for i in range(1,no+1,1):
        if no % i == 0:
            sum = sum = i

    if sum == no:
        print("the number is perfect number")
    else:
        print("the number is not perfect number")
if __name__ == "__main__":
    factor()