def maximum(Data):
    max = Data[0]
    for no in Data:
        if (no > max):
            max = no
    return max

def main():
    Data = []
    size = int(input("enter the no of elements: "))
    print("enter the elements: ")
    for i in range(size):
        no = int(input())
        Data.append(no)

    ans = maximum(Data)
    print("the maximum number is: ",ans)

if __name__ == "__main__":
    main()