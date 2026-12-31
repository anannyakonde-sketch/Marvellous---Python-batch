def Prime(no):
    for i in range(2,no,1):
        if ((no % i) == 0):
            return False
    return True
def main():
    no = int(input("enter a number: "))
    ans = Prime(no)
    if (ans == True):
        print("it is a prime number")
    else:
        print("it is not a prime number")

if __name__ == "__main__":
    main()