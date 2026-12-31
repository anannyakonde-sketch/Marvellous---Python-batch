def Add(no1,no2):
    return no1 + no2

def main():
    value1 = int(input("enter first number:"))
    value2 = int(input("enter second number:"))
    ans = Add(value1,value2)
    print("the addition is: ",ans)

if __name__ == "__main__":
    main()