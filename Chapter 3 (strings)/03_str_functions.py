name = "dhiraj is a student"

print(len(name))
print(name.count("d"))
print(name.endswith("dent")) # case sensitive
print(name.startswith("dhi"))

print("\n")

print(name.capitalize())
print(name.upper())
print(name.lower())
print(name.title())

print("\n")

print(name.find("raj"))  # find() returns the index of first occurrence.
print(name.find("d"))

print(name.replace("d", "4")) # replace(old word, new word) replaces the old word with the new word in the string.
print(name.replace("st", "**"))
print(name.replace("s", "**"))