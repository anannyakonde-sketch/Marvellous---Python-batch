def sum():
    no = int(input("enter a number:"))
    sum = 0
    while no > 0:
        digit = no % 10
        sum = sum + digit
        no = no // 10

    print("sum of digits:",sum)
if __name__ == "__main__":
    sum()