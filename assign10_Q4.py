def even():
    no = int(input("enter a number:"))
    for i in range(2,no+1,1):
        if ((i % 2) == 0):
          print(i)

if __name__ == "__main__":
    even()