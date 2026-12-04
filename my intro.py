def intro():
    name = "Samiya"
    print("My name is ", name)
intro()


def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)

num = int(input("Enter any number:"))

if num < 0:
    print("No factorial of negative")
else:
    print(f"factorial of {num} is ", factorial(num))


def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    return x/y

num1 = float(input("Enter 1 number:"))
num2 = float(input("Enter 2 number:"))

print(f"Addition of {num1} and {num2} is {add(num1,num2)}")
print(f"Subtraction of {num1} and {num2} is {subtract(num1,num2)}")
print(f"Multiplication of {num1} and {num2} is {multiply(num1,num2)}")
print(f"Division of {num1} and {num2} is {divide(num1,num2)}")
