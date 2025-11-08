#file handling in python

file = open ("lesson49/sample.txt", "r")

content = file.read()

print(content)

file.close()

# using with statement

with open("lesson49/sample.txt", "r") as file:

    content = file.read()

 #writting to a file
 
    print(content)

file = open("lesson49/sample.txt", "w")

file.write("hello world")

file.close()

file3 = open("lesson49/sample.txt", "a")

file3.write("\nwelcome to codingal")

file3.close()