def count_digits():
    no = int(input("Enter a number:"))
    count = len(str(no))
    print("Number of digits =", count)


if __name__ == "__main__":
    count_digits()