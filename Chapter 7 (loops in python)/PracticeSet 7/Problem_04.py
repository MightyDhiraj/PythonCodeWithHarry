# Write a program to find whether a given number is prime or not.

n = int(input("Enter a number: "))

for i in range(2, n):
    if(n%i) ==0:
        print("number is not  prime.")
        break

else:
    print("number is prime.")

for i in range(4, -4):          #print nothing because it the default step in range is plus 1
    print(i)