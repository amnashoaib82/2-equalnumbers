def checkifsame(a, b):
    if(a ^ b):
        print("numbers are not equal")
    else:
        print("numbers are equal")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
checkifsame(a, b)
    