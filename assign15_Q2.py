checkeven = lambda no: (no % 2 == 0)
def main():
    Data = []
    size = int(input("enter the number of elements: "))
    print("enter the elements:")
    for i in range(size):
        no = int(input())
        Data.append(no)

    print(Data)

    FData = list(filter(checkeven,Data))
    print("Data after filter is: ",FData)

if __name__ == "__main__":
    main()