bill = float(input("Enter the total bill: "))
tip_percentage = float(input("Enter tip %: ")) / 100
num_people = int(input("Enter total people num: "))
tip = bill * tip_percentage
total_bill = bill + tip
bill_per_person = total_bill / num_people

print(f"Total bill: {total_bill:.2f}")
print(f"Tip amount: {tip:.2f}")
print(f"Bill per person: {bill_per_person:.2f}")
