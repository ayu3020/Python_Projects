# temperature converter

temp = float(input("enter the temperature:"))
unit = input("celcius or fahrenheit ?" )

if unit == 'c' or unit == 'C' :
    f=(temp*1.8)+32
    print(f"temp in fahrenheit {f}")
elif unit == 'f'or unit == 'F' :
    c=(temp-32)+(5/9)
    print(f"temp in celcius {c}")
else:
    print("wrong unit")

   
