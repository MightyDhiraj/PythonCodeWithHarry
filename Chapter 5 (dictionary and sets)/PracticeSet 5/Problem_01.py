# Write a program to create a dictionary of Bamglawords with values as their English translation.
# Provide user with an option to look it up!

words = {
    "Shahajjo" : "Help",
    "Kedara" : "Cahir",
    "Biral" : "Cat"
}

# word = input("Enter the word you want meaning of: ") ---If the word doesn't exist then it will give key error
# print(words[word])                                      so, get fuction is used

word = input("Enter the word you want meaning of: ")
print(words.get(word))