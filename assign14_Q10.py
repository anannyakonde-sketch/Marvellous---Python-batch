largest = lambda no1,no2,no3: max(no1,no2,no3)

def main():
    no1 = int(input("enter first number: "))
    no2 = int(input("enter second number: "))
    no3 = int(input("enter third number: "))

    result = largest(no1,no2,no3)
    print("the largest number is: ",result)

if __name__ == "__main__":
    main()