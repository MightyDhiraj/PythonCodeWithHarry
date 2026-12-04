# Repeat program 4 for a list of such words to be censored.

# A file contains a word "Donkey" multiple times. 
# You need to write a program which replace this word with ##### 
# by updating the same file.

words = ["Donkey", "bad", "kharap"]

with open("file2.txt", "r") as f:
    content = f.read()

for word in words:
    content = content.replace(word, "#"*len(word))

with open("fileOutput2.txt", "w") as f:
    f.write(content)

