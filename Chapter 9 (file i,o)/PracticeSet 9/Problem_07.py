# Write a program to find out the line number where python is present 
# form ques 6. 

with open("log.txt") as f:
    lines = f.readlines()

lineno = 1
for line in lines:
    if("python" in line):
        print(f"Yes python is present. Line no: {lineno}")
        break
    lineno += 1

else:
    print("No Python is not present")

# When for loop break 
# the concatinated else will also dont work further.