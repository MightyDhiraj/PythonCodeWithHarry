name = "Dhiraj"

print(name[0:3])  # excluding the last index 3

print(" ")

print(name[-4: -1]) # excluding the last index -1
print(name[2:5])

# Dhiraj
# 0123456

print(" ")

print(name[:6]) # is same as print(name[0:6])
print(name[0:]) # is same as print(name[0:len(name)])

print(name[-6: 0]) # Wrong output, Because python interprets both -6 and 0 as 0
print(name[-6:]) # Output: Dhiraj, because it starts from -6 and goes till the end of the string