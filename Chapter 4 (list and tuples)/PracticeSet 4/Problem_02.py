# Write a program to accept marks of 6 studentes and display them in a sorted manner.

marks = []

# marks.append(input("Enter Marks: ")) ---wrong ---will be alphabetically sorted
marks.append(int(input("Enter Marks: "))) # now right
marks.append(int(input("Enter Marks: ")))
marks.append(int(input("Enter Marks: ")))
marks.append(int(input("Enter Marks: ")))
marks.append(int(input("Enter Marks: ")))
marks.append(int(input("Enter Marks: ")))
marks.append(int(input("Enter Marks: ")))

marks.sort()
print(marks.sort()) # retun none as it is list not tuple so no new list is created rather only the previous one is modified
print(marks)