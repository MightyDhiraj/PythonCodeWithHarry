a = int(input("Enter your age: "))

# If elif else ladder
# if else and elif statements are a multiway decision taken by our program due to certain condition in our code.

if(a>=18):
    print("You are above the age of consent.")
    print("Good for you.")

elif(a<0):
    print("You are entering an invalid age.")

elif(a==0):
    print("You are entering 0 which is not an valid age.")

else:
    print("You are below the age of consent.")

print("End of program.")

