# Program 2: Find the sum of first N natural numbers
# Author: Ajay

def sum_of_natural_numbers(n):
    return n * (n + 1) // 2

number = int(input("Enter a number: "))
result = sum_of_natural_numbers(number)
print(f"The sum of the first {number} natural numbers is {result}")