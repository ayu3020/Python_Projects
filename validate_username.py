# validate user input
#1.username should have upto 12 char
#2. username must not contain any spaces
#3.username must not contain digits

user =input("enter the username:")

if len(user)>12 :
    print("username has to be upto 12 char")
elif  not user.find(" ") == -1:
    print("can't contain spaces") 
elif not user.isalpha():
    print("can't contain any digits")       
else:
    print(user)    