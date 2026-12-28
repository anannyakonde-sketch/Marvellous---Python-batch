Divisible = lambda no: (no % 5 == 0)

no = int(input("enter a number:"))
result = Divisible(no)
if (result == True):
    print(True)
else:
    print(False)
