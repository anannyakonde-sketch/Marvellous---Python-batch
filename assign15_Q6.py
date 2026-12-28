from functools import reduce
maximum = lambda no1,no2: min(no1,no2)

def main():
    Data = []
    size = int(input("enter the no of elements: "))
    print("enter the number:")
    for i in range(size):
        no = int(input())
        Data.append(no)

    print(Data)

    RData = reduce(maximum,Data)
    print("the data after reduce:",RData)

if __name__ == "__main__":
    main()
