# Program 16: All in-built functions of List
# Author: Ajay

my_list = [3, 8, 4, 1, 5, 97, 2, 6, 5, 3, 5]

# Appending and Inserting
my_list.append(7)
print("Appended list:", my_list)
my_list.insert(2, 8)
print("Inserted list:", my_list)

# Removing elements
my_list.remove(5)
print("Removed list:", my_list)
popped_element = my_list.pop(3)
print("Popped element:", popped_element)
print("List after pop:", my_list)

# Sorting and Reversing
my_list.reverse()
print("Reversed list:", my_list)
my_list.sort()
print("Sorted list:", my_list)

# Other useful functions
print("Count of 5:", my_list.count(5))
print("Index of 8:", my_list.index(8))
print("Length of list:", len(my_list))
print("Maximum value:", max(my_list))
print("Minimum value:", min(my_list))