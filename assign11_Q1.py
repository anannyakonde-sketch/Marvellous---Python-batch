def check_even():
    no = int(input("enter a number:"))
    if no <= 1:
        print("invalid number")

    else:
        for i in range(2,no):
            if no % i == 0:
                print("the number is not prime")
                break
        else:
                print("the number is prime")

if __name__ == "__main__":
    check_even()

