# importing the library pandas
import pandas as pd

name = input('Please Enter your name: ').upper()
data = pd.read_csv('nato_phonetic_alphabet.csv')
# creating the nato dict
nato_alphabet = {row.letter:row.code for index,row in data.iterrows()}
# List of Nato
nato_list = [nato_alphabet[letter] for letter in name]
print(nato_list)