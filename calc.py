def add(a, b):
    return a + b

def subs(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        print("cannot divide by zero")
    else:
        return a/b
    
print("SIMPLE CALCULATOR")
print("\n choose the operation u want to perform")
print("\n 1.- Add")
print("\n 2- Substract")
print("\n 3- Multiply")
print("\n 4- divide")

choice=int(input("enter ur choice(1,2,3,4)"))

x=int(input("enter first number"))
y=int(input("enter second number"))

if choice==1:
    print(add(x,y))
elif choice==2:
    print(subs(x,y))
elif choice==3:
    print(multiply(x,y))
elif choice==4:
    print(divide(x,y))
else:
    print("invalid input")