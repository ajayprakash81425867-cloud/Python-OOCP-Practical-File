# Program 8: Find uncommon words from two strings
# Author: Ajay

def find_uncommon_words(str1, str2): 
    words1 = str1.split() 
    words2 = str2.split() 
    
    word_count = {} 
    for word in words1: 
        word_count[word] = word_count.get(word, 0) + 1 
    for word in words2: 
        word_count[word] = word_count.get(word, 0) + 1 
        
    uncommon_words = [word for word, count in word_count.items() if count == 1] 
    return uncommon_words 

str1 = input("Enter the first string: ") 
str2 = input("Enter the second string: ") 
uncommon_words = find_uncommon_words(str1, str2) 
print(f"The uncommon words are: {uncommon_words}") 