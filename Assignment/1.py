# Create a program that reads a file and writes a modified version to a new file.
file = open("original.txt", "w")
file.write("This is my first file.\n")
file.close()

file = open("original.txt", "r")
data = file.read()
file.close()

# Append data to a new file
file = open("original.txt", "a")
file.write("This is my second line.")
print(data)
file.close()
