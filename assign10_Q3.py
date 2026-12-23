def factorial():
    no = int(input("enter a number:"))
    fact = 1
    for i in range(1,no+1,1):
        fact = fact * i
    print("factorial is:",fact)

if __name__ == "__main__":
    factorial()