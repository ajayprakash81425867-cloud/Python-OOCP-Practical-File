# Program 6: Print all even and odd numbers in a range
# Author: Ajay

def even_odd_in_range(start, end):
    even_numbers = []
    odd_numbers = []
    for num in range(start, end + 1):
        if num % 2 == 0:
            even_numbers.append(num)
        else:
            odd_numbers.append(num)
    return even_numbers, odd_numbers 

start = int(input("Enter the start of the range: ")) 
end = int(input("Enter the end of the range: ")) 
even_numbers, odd_numbers = even_odd_in_range(start, end) 
print(f"Even numbers between {start} and {end}: {even_numbers}") 
print(f"Odd numbers between {start} and {end}: {odd_numbers}") 