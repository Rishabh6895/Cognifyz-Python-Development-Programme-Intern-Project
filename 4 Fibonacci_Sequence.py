n=int(input("Enter the number of terms:"))
count=0
a=0
b=1
print("Fibonacci seq:")
if n<=0:
    print("Please enter a positive integer")
elif n==1:
    print(a)
else:
    while count<n:
        print(a)
        c=a+b
        a=b
        b=c
        count+=1
        