
with open ("students.txt","w") as file:
    file.write("Rafay CH AKA Young OG\n")
    file.write("I Love Rapping.\n")
    file.write("Urdu hiphop is my home.\n")
    file.write("I Will be the best rapper alive\n")

print("File written successfully.")



with open("new file.txt", "x") as file:
    file.write("This is my new file.\n")
    file.write("I am learning Python file handling.\n")
    file.write("It's fun to code!\n")

    import os

if os.path.exists("students.txt"):
    print("The file exists.")
else:
    print("The file does not exist.")

