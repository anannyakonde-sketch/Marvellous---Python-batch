Greater = lambda value:(len(value) > 5)

def main():
    Data = []
    size = int(input("enter the no of strings: "))
    print("enter the string")
    for i in range(size):
        value = input()
        Data.append(value)
    print(Data)

    FData = list(filter(Greater,Data))
    print("data after Filter is: ",FData)


if __name__ == "__main__":
    main()
