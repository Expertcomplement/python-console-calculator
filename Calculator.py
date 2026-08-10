def add(a,b):
    #Function to add two numbers
    s=a+b
    return s
def subtract(a,b):
    #Function to subtract two numbers
    d=a-b
    return d
def multiply(a,b):
    #Function to multiply two numbers
    p=a*b
    return p
def divide(a,b):
    #Function to divide two numbers
    q=a/b
    return q
def percentage(a,b):
    #Function to calculate a percentage of a number
    return (a/100)*b
def power(a,b):
    #Function to calculate the power of a given number
    return a**b
def square_root(a):
    #Function to get the square root of a number
    return a**0.5
def calculator():
    ch="yes"
    history=[]
    while ch=="Yes" or ch=="yes" or ch=="Y" or ch=="y":
        operation=input("Enter operation:")
        if operation=="+":
            res=add(x,y)
            print(res)
            history.append(res)
        elif operation=="-":
            res=subtract(x,y)
            print(res)
            history.append(res)
        elif operation=="*":
            res=multiply(x,y)
            print(res)
            history.append(res)
        elif operation=="/":
            try:
                res=divide(x,y)
                print(res)
                history.append(res)
            except ZeroDivisionError:
                print("Impossible to divide by zero")
        elif operation=="%":
            res=percentage(x,y)
            print(res)
            history.append(res)
        elif operation in "Hh":
            print(history)
        elif operation=="^":
            res=power(x,y)
            print(res)
            history.append(res)
        elif operation=="s":
            res=square_root(x)
            print(res)
            history.append(res)
        else:
            print("Invalid Input")
        ch=input("Do you want to continue(Yes/No) ?")
#main
try:
    print("===================================")
    print("     PYTHON CONSOLE CALCULATOR")
    print("===================================")
    print("\n")
    print("Available operations")
    print("--------------------")
    print("1.+ Addition\n2.- Subtraction\n3.* Multiplcation\n4./ Division\n5.% Percentage\n6.^ Power\n7.s Square Root\n8.H View history")
    x=float(input("Enter the first number:"))
    y=float(input("Enter the second number:"))
    calculator()
except ValueError:
    print("Invalid input")