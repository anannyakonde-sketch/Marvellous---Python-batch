
import MarvellousNum

def ListPrime():
    Data = []
    size = int(input("enter no of elements: "))

    print("enter numbers: ")
    for i in range(size):
        no = int(input())
        Data.append(no)

    sum = 0

    for no in Data:
        ans = MarvellousNum.ChkPrime(no)

        if (ans == True):
            sum = sum + no

    print("addition of prime numbers is:", sum)


if __name__ == "__main__":
    ListPrime()
    