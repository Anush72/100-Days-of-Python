# List Comprehension
numbers = [1,2,3]
new_list = [x+1 for x in numbers]
print(new_list)


products = {"Laptop": 1000, "Mouse": 50, "Keyboard": 100}

names = ['Alex','Beth','Caroline','Dave','Eleanor','Freddie']
upper_name = [name.upper() for name in names]
print(upper_name)


# Coding Exercise
# Squaring Numbers
numbers = [1,1,2,3,5,8,12,21,34,55]
square_numbers = [number**2 for number in numbers]
print(square_numbers)

# Filtering Even Numbers
list_of_strings = ['9','0','32','8','2','8','64','29','42','99']
numbers = [int(number) for number in list_of_strings]
result = [number for number in numbers if number%2 ==0]
print(result)

# Data Overlap
first_list = [1,2,3]
second_list = [2,3,4]

common_number = [num for num in first_list if num in second_list]
print(common_number)