print("1 for Addition")
print("2 for subtraction")
print("3 for Multiplication")
print("4 for Division")

a = int(input("Enter the number: "))
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        print("Cannot divide a number by 0")
    
if a>=1 and a<=4:
    n1 = float(input("Enter the number1: "))
    n2 = float(input("Enter the number2: "))
    if(a==1):
        print(f"The sum of {n1},{n2} is",add(n1,n2))
    elif(a==2):
        print(f"The Difference of {n1},{n2} is",subtract(n1,n2))
    elif(a==3):
        print(f"The Product of {n1},{n2} is",multiplication(n1,n2))
    elif(a==4):
        print(f"The division of {n1},{n2} is",division(n1,n2))
else:
    print("Enter valid number")
        
