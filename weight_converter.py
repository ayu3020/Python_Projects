# Weight Converter

weight =float(input("what is your weight:"))
unit = input("kilograms or pounds ?")

if unit == "pounds":
    p=weight*2.205
    print(f"weight in pounds is {p}")
elif unit == "kilograms" :
    k=weight/2.205
    print(f"weight in kilograms is {k}")
else:
    print("wrong metric")        