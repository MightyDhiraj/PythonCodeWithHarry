# Write a program to calculate the factorial of a given number using for loop

n = int(input("Enter the number: "))

product = 1
for i in range(n):
    product = product * (i+1)

print(f"The factorial of {n} is {product}")