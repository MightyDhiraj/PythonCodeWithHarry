s1 = {1, 45, 6, 78}
s2 = {7, 8, 1, 78}

print(f"s1 = {s1}")
print(f"s2 = {s2}")

print("")

# union
print(s1.union(s2))
print(s1 | s2)

print("")

# intersection
print(s1.intersection(s2))
print(s1 & s2)

print("")

# difference
print(s1.difference(s2))
print(s1 - s2)

print("")

# symmetric difference --- (S1 | S2) - (S1 & S2)
print(s1.symmetric_difference(s2))
print(s1 ^ s2)

print("")

# is subset?
print({1, 6}.issubset(s1))