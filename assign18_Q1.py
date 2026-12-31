def summation(values):
    sum = 0
    for x in values:
        sum = sum + x
    return sum

def main():
    Data = []
    size = int(input("enter the no of elements: "))
    print("enter the elements: ")
    for i in range(size):
        no = int(input())
        Data.append(no)

    ans = summation(Data)
    print("the summation is: ",ans)

if __name__ == "__main__":
    main()