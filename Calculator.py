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
def calculator():
    ch="yes"
    while ch=="Yes" or ch=="yes" or ch=="Y" or ch=="y":
        operation=input("Enter operation:")
        if operation=="+":
            res=add(x,y)
            print(res)
        elif operation=="-":
            res=subtract(x,y)
            print(res)
        elif operation=="*":
            res=multiply(x,y)
            print(res)
        elif operation=="/":
            try:
                res=divide(x,y)
                print(res)
            except ZeroDivisionError:
                print("Impossible to divide by zero")
        else:
            print("Invalid Input")
    ch=input("Do you want to continue(Yes/No) ?")
#main
try:
    print("===================================")
    print("     PYTHON CONSOLE CALCULATOR")
    print("===================================")
    print("Available operations")
    print("1.+ Addition\n2.- Subtraction\n3.* Multiplcation\n4. / Division")
    x=float(input("Enter the first number:"))
    y=float(input("Enter the second number:"))
    caluclator()
except ValueError:
    print("Invalid input")