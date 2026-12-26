name = input("Enter your first name and last name: ")
initials = name.split()
print(f"Your initials are: {initials[0][0].upper()}.{initials[-1][0].upper()}.")
