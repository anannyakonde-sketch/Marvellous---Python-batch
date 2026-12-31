def ChkNum(no):
    if (no % 2 == 0):
        return True
    else:
        return False

def main():
    no = int(input("enter a number: "))
    ans = ChkNum(no)
    if (ans == True):
        print("Even number")
    else:
        print("Odd number")

if __name__ == "__main__":
    main()    