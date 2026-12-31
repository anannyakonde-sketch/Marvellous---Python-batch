def Pattern(no):
    for i in range(no):
        print("* " * no)


def main():
    value = int(input("Enter number: "))
    Pattern(value)


if __name__ == "__main__":
    main()