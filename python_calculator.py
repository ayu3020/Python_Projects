#Python Calculator

operator=input("enter the following operator (+,-,*,/) to continue the calculation:")
num1=float(input("enter 1st num:"))
num2=float(input("enter 2nd num:"))

if operator == "+" :
   print(num1+num2)
elif operator =="-" :
   print(num1-num2)
elif operator == "*" :
   print(num1*num2)
elif operator == "/" :
   print(num1/num2)
else:
   print("oops wrong operator")         
     
