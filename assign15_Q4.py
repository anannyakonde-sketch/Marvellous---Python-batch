from functools import reduce
addition = lambda no1,no2: no1 + no2

def main():
    Data = []
    size = int(input("enter the no of elements: "))
    for i in range(size):
        no = int(input())
        Data.append(no)

    print(Data)

    RData = reduce(addition,Data)
    print("the data after reduce is: ",RData)

if __name__ == "__main__":
    main()