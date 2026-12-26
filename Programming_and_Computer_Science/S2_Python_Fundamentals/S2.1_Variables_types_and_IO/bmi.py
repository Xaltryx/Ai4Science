weight_in_kg = float(input("Enter your weight in kg: "))
height_in_m = float(input("Enter your height in m: "))
bmi = weight_in_kg / (height_in_m**2)
print(f"Your BMI is {bmi:.1f}.")
