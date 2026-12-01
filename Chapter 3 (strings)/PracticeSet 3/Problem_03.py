# Write a program to detect double space in a string.

name = "Dihraj is a good  boy and  "
print(name.find("  ")) 

name = "Dihraj is a good boy and  "
print(name.find("  ")) 

name = "Dihraj is a good boy and" #--- return -1 if didn't find ant occurrence 
print(name.find("  ")) 



