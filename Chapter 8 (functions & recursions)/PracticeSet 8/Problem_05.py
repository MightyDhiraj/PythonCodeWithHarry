# Write a python fuction to print first n lines of the following pattern:
# ***
# **   -for n=3
# *

def pattern(n):
    if(n==0):
        return # return mean function ends it will not proceed further
    print("*"*n)
    pattern(n-1)

pattern(5)