square = lambda no: no*no

def main():
    Data = []
    size = int(input("enter the no of elements:"))
    print("enter the elements: ")
    for i in range(size):
        no = int(input())
        Data.append(no)
    print(Data)

    MData = list(map(square,Data))
    print("Data after map is: ",MData)

if __name__ == "__main__":
    main()