def maximum(Data):
    min = Data[0]
    for no in Data:
        if (no < min):
            min = no
    return min

def main():
    Data = []
    size = int(input("enter the no of elements: "))
    print("enter the elements: ")
    for i in range(size):
        no = int(input())
        Data.append(no)

    ans = maximum(Data)
    print("the minimum number is: ",ans)

if __name__ == "__main__":
    main()