checkeven = lambda no: (no % 2==0)

no = int(input("enter a number:"))
result = checkeven(no)

if (result == True):
    print(True)
else:
    print(False)