gram_of_water = float(input("Enter the amount of water in grams: "))
moles = gram_of_water / 18.01528
molecules = moles * 6.022e23
print(f"The number of moles in {gram_of_water} grams of water is {moles:.3f}.")
print(f"The number of molecules in {gram_of_water} grams of water is {molecules:.3e}.")
