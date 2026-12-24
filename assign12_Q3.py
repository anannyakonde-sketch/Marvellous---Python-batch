def addition(value1,value2):
    result = value1 + value2
    return result

def subtraction(value1,value2):
    result = value1 - value2
    return result 

def multiplication(value1,value2):
    result = value1 * value2
    return result
    
def division(value1,value2):
    result = value1 / value2
    return result
def main():
    no1 = int(input("enter first number:"))
    no2 = int(input("enter second number:"))

    ans = addition(no1,no2)
    print("addition is",ans)

    ans = subtraction(no1,no2)
    print("subtraction is",ans)

    ans = multiplication(no1,no2)
    print("multiplication is",ans)

    ans = division(no1,no2)
    print("division is",ans)

if __name__ == "__main__":
    main()