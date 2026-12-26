seconds = int(input("Enter time in seconds: "))
hours = seconds // 3600
minutes = seconds % 3600 // 60
print(f"{hours}:{minutes:02d}:{seconds % 60:02d}")
