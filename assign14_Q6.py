checkodd = lambda no: (no % 2 !=0)

no = int(input("enter a number:"))
result = checkodd(no)

if (result == True):
    print(True)
else:
    print(False)