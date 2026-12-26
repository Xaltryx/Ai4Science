phrase = input("Enter a phrase: ")
phrase_lower = phrase.lower()
count_a = phrase_lower.count("a")
count_e = phrase_lower.count("e")
count_i = phrase_lower.count("i")
count_o = phrase_lower.count("o")
count_u = phrase_lower.count("u")
total_vowels = count_a + count_e + count_i + count_o + count_u
print(f"{phrase} contains {total_vowels} vowels.")
