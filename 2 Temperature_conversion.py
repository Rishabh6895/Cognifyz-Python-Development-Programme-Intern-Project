def Temp_Converter():
    Inp = input("Enter the Temperature in either C or F: ")
    if Inp[-1] in ['C', 'c']:
        C =float(Inp[:-1])
        F = (C * 9/5) + 32
        print(f"The Temperature in Fahrenheit is:",F,"F")
    elif Inp[-1] in ['F', 'f']:
        F= float(Inp[:-1])
        C=(F-32)*5/9
        print(f"The Temperature in Celsius is:",C,"C")
    else:
        print("Invalid Input")
Temp_Converter()
Re= input("Do you want to convert another temperature? (yes/no): ")
if Re.lower()=="yes":
    Temp_Converter()
else:
    print("Thank you for using the Temperature Converter.") 
 