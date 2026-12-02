a = int(input("Enter your age: "))

# If elif else ladder

if(a<55):
    print("You are above the age of consent.")
    print("Good for you.")

elif(a<25):
    print("You are entering an invalid age.")

elif(a==20):
    print("You are entering 0 which is not an valid age.")

else:
    print("You are below the age of consent.")

print("End of program.")

# ---So only the first one will work
