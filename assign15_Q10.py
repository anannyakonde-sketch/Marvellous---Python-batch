
even = lambda no: (no % 2 == 0)
count = lambda Data: len(Data)

def main():
    Data = []
    size = int(input("enter the no of elements: "))

    print("enter the numbers: ")
    for i in range(size):
        no = int(input())
        Data.append(no)

    print(Data)

    FData = list(filter(even, Data))
    print("data after Filter is:", FData)

    print("count of even numbers is:", count(FData))


if __name__ == "__main__":
    main()
