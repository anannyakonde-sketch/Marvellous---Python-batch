def palindrome():
    no = int(input("Enter a number:"))
    original = no
    rev = 0

    while no > 0:
        digit = no % 10
        rev = rev * 10 + digit               
        no = no // 10

    print("Reverse =", rev)

    if original == rev:
        print("it is palindrome")
    else:
        print("it is not a plaindrome")


if __name__ == "__main__":
    palindrome()