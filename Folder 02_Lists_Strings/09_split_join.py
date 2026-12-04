# Program 9: Split and join a string
# Author: Ajay

def split_and_join_string(input_string, delimiter=" "): 
    words = input_string.split() 
    joined_string = delimiter.join(words) 
    return words, joined_string 

input_string = input("Enter a string: ") 
words, joined_string = split_and_join_string(input_string) 
print(f"List of words: {words}") 
print(f"Joined string: {joined_string}") 