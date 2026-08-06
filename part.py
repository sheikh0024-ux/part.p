# Reading the entire file content
with open("sample.txt", "r") as file:
    content = file.read()
    print(content)

# Reading line by line
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())
# Writing text to a file
with open("sample.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("Writing Python code.\n")
# Appending text to a file
with open("sample.txt", "a") as file:
    file.write("This line is appended.\n")
import os

if os.path.exists("sample.txt"):
    print("File exists!")
else:
    print("File not found.")
