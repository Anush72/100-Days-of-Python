# opening the file
# file = open(file='my_file.txt')
# contents = file.read()
# print(contents)
# file.close()

# Reading file
with open('my_file.txt') as file:
    contents =file.read()
    print(contents)

# writing file
with open("my_file.txt",mode='a') as file:
    file.write("\n New text")
