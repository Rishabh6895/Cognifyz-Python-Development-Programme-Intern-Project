a= float(input("Enter first number:"))
b= float(input("Enter second number:"))
operation= input("Enter operation (+, -, *, /): ")
if operation=='+':
    result= a+b
    print("The result is:", result)
elif operation=='-':
    result= a-b
    print("The result is:", result) 
elif operation=='*':
    result= a*b
    print("The result is:", result)
elif operation=='/':
    if b!=0:
        result= a/b
        print("The result is:", result)
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Invalid operation")  