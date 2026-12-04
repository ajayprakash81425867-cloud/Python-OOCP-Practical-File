# Program 10: Sort dictionary by keys and values
# Author: Ajay

def sort_dict_by_keys(input_dict):
    return dict(sorted(input_dict.items()))

def sort_dict_by_values(input_dict):
    return dict(sorted(input_dict.items(), key=lambda item: item[1]))

input_dict = {'apple': 5, 'banana': 3, 'orange': 2, 'mango': 7, 'grape': 4}
sorted_by_keys = sort_dict_by_keys(input_dict)
sorted_by_values = sort_dict_by_values(input_dict)

print(f"Dictionary sorted by keys: {sorted_by_keys}")
print(f"Dictionary sorted by values: {sorted_by_values}")