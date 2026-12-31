def count(Data,x):
    count = 0
    for i in Data:
        if(i == x):
            count = count + 1

    return count



def main():
    size = int(input("enter no of elements: "))
    print("enter the number: ")
    Data = []
    for i in range(size):
        no = int(input())
        Data.append(no)

    x = int(input("enter the element to search: "))
    ans = count(Data,x)
    print("the frequency of element is: ",ans)

if __name__ == "__main__":
    main()