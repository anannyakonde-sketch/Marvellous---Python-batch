divisible = lambda no:((no % 5) == 0) and ((no % 3) == 0)

def main():
    Data = []
    size = int(input("enter the no of elements: "))
    print("enter the numbers: ")
    for i in range(size):
        no = int(input())
        Data.append(no)
    print(Data)

    FData = list(filter(divisible,Data))
    print("data after Filter is: ",FData)


if __name__ == "__main__":
    main()
