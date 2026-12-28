cube = lambda no: no * no * no
def main():
    no = int(input("enter a number:"))
    ans = cube(no)
    print("the cube of a number:",ans)

if __name__ == "__main__":
    main()