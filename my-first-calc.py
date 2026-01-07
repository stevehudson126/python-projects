import math

def add(num1, num2):
    return num1 + num2

def substract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def devide(num1, num2):
    if num1 < 0:
        print("Error")
    return num1 / num2

def power(num1, num2):
    return num1 ** num2

option = ['1: +', '2: -', '3: *', '4: /', '5: **']
print(option)
choice = int(input("Enter your choice in Numbers: "))
num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))


def calc():
    if choice == 1:
        result = add(num1, num2)

    elif choice == 2:
        result = substract(num1, num2)

    elif choice == 3:
        result = multiply(num1, num2)

    elif choice == 4:
        result = devide(num1, num2)

    elif choice == 5:
        result = power(num1, num2)
        
    print("Result: ", result)
calc()