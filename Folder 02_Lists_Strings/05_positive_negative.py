# Program 5: Find positive and negative numbers in a list
# Author: Ajay

def separate_positive_negative(numbers):
    positive_numbers = []
    negative_numbers = []
    for num in numbers:
        if num >= 0:
            positive_numbers.append(num)
        else:
            negative_numbers.append(num)
    return positive_numbers, negative_numbers 

numbers = list(map(int, input("Enter the numbers separated by space: ").split())) 
positives, negatives = separate_positive_negative(numbers) 
print(f"Positive numbers: {positives}") 
print(f"Negative numbers: {negatives}") 