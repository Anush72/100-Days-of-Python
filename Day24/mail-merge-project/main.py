#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".

#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

# Opening the name text

with open(r"Input\Names\invited_names.txt") as file:
    name_list = file.readlines()

# Opening the template
for name in name_list:
    with open("Input/Letters/starting_letter.txt") as template:
        letter = template.readlines()
        letter.remove('Dear [name],\n')
        letter.insert(0,f'Dear {name}')
        with open(f'Output/invitation_for_{name.strip()}.text','w') as file:
            file.write("".join(letter))


