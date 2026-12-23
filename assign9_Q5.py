def Divisibility():
    no = int(input("enter a number:"))
    if (((no % 3) == 0) and ((no % 5) == 0)):
        print("the number is divisible by 3 and 5")

    else:
        print("the number is not divisible")

if __name__ == "__main__":
    Divisibility()
