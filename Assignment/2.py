# Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
try:
    file = open("filename.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("File not found.")
