import math

def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return a * b
def div(a, b):
    return a / b
def pow(a, b):
    return a ** b
def sqrt(a):
    return math.sqrt(a)

operations = ["+", "-", "*", "/", "**", "square", "exit"]
ops = input('+, -, *, /, **, square or exit? : ')

while ops in operations:
    if ops == ('exit'):
        print('Hope we helped!')
        break

    try:
        a = float(input("Enter first number: "))
    except ValueError:
        print("This is not a number :(")
        continue
    try:
        b = float(input("Enter second number: "))
    except ValueError:
        print("This is not a number :(")
        continue

    if ops == ('+'):
        print(add(a, b))
    elif ops == ('-'):
        print(sub(a, b))
    elif ops == ('*'):
        print(mul(a, b))
    elif ops == ('/'):
        print(div(a, b))
    elif ops == ('**'):
        print(pow(a, b))
    else:
        print(sqrt(a))


    ops = input(('+, -, *, /, **, square or exit? : '))

else:
    print("Invalid input. Provide one of the sympols asked")
