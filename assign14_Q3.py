greater = lambda no1,no2 :  no1 > no2

def main():
        value1 = int(input("enter first number:"))
        value2 = int(input("enter second number:"))
        result = greater(value1,value2)
        if (result == True):
             print("the number greatest is:",value1)
        else:
             print("the number greatest is:",value2)


if __name__ == "__main__": 
     main()