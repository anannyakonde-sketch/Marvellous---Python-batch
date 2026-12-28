square = lambda no : no **2
def main():
    no = int(input("enter a number: "))
    ans = square(no)
    print("the square of the number is: ",ans)

if __name__ == "__main__":
    main()