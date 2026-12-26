temp = input("Enter temp with unit (e.g. 32F, 100C): ")
if temp[-1].upper() == "F":
    celsius = (float(temp[:-1]) - 32) * 5 / 9
    print(f"{temp} is {celsius:.2f}C")
    kelvin = celsius + 273.15
    print(f"{temp} is {kelvin:.2f}K")
elif temp[-1].upper() == "C":
    fahrenheit = (float(temp[:-1]) * 9 / 5) + 32
    print(f"{temp} is {fahrenheit:.2f}F")
    kelvin = float(temp[:-1]) + 273.15
    print(f"{temp} is {kelvin:.2f}K")
elif temp[-1].upper() == "K":
    celsius = float(temp[:-1]) - 273.15
    print(f"{temp} is {celsius:.2f}C")
    fahrenheit = (celsius * 9 / 5) + 32
    print(f"{temp} is {fahrenheit:.2f}F")
else:
    print("Invalid temperature unit. Please use 'C', 'F', or 'K'.")
