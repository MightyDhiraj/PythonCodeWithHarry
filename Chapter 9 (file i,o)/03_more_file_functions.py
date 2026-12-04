f = open("file.txt")

# lines = f.readlines()  # --- return a list
# print(lines, type(lines))

line1 = f.readline()
print(line1, type(line1))
line2 = f.readline()
print(line2, type(line2))
line3 = f.readline()
print(line3, type(line3))
line4 = f.readline()
print(line4, type(line4)) # In file.txt, you did not press Enter after typing 
                          # "Twinkle Twinkle little star", 
                          # so the file ends right after the letter r.

                        #   Every line in a text file ends with an invisible newline character
                        #  (\n)—except the very last line, unless you manually create 
                        # an empty line underneath it.
print("")

line5 = f.readline()
print(line5, type(line5))

print(line5 == None)
print(line5 == "")

f.close()