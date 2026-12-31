import Arithmatic
def main():
    value1 = int(input("enter first number:"))
    value2 = int(input("enter second number:"))

    ans = Arithmatic.Add(value1,value2)
    print("the addition is: ",ans)

    ans = Arithmatic.Sub(value1,value2)
    print("the subtraction is: ",ans)

    ans = Arithmatic.Mult(value1,value2)
    print("the multiplication is: ",ans)

    ans = Arithmatic.Div(value1,value2)
    print("the division is: ",ans)

if __name__ == "__main__":
    main()