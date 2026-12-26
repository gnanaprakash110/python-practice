print("----SIMPLE CALCULATOR----")

num1=float(input("Enter first number:"))
num2=float(input("Enter second number:"))

print("1. Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")

choice=int(input("Enter your choice:"))

if choice==1:
    result=num1+num2
    print("Result:",result)

elif choice==2:
    result=num1-num2
    print("Subtraction:",result)

elif choice==3:
    result=num1*num2
    print("multiplication:",result) 

elif choice==4:
    if num2!=0:
        result=num1/num2
        print("Division:",result)
    else:
        print("cannot divided by zero")
else:
    print("invalid choice")        
