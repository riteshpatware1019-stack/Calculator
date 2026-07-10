X=int(input("Enter first number: "))
Y=int(input("Enter second number: "))
Operator=input("Enter a operator[+,-,*,/]: ")

if Operator=="+":
    print("Addition is ",X+Y)
elif Operator=="-":
    print("Subtraction is ",Y-X)
elif Operator=="*":
    print("Multiplication is ",Y-X)
elif Operator=="/":
    if b>0:
        print("Division is ",X/Y)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid Operator")

    