# Program 7: Sort the values of list using another list
# Author: Ajay

def sort_by_another_list(list_to_sort, sorting_list):
    # Pair the elements of the two lists
    paired_lists = list(zip(sorting_list, list_to_sort))
    # Sort the pairs based on the first elements
    paired_lists.sort()
    # Extract the sorted values of list_to_sort
    sorted_list = [item[1] for item in paired_lists]
    return sorted_list

list_to_sort = list(map(int, input("Enter the values of the list to sort, separated by spaces: ").split()))
sorting_list = list(map(int, input("Enter the values of the sorting list, separated by spaces: ").split()))

if len(list_to_sort) != len(sorting_list):
    print("Both lists must have the same number of elements.")
else:
    sorted_list = sort_by_another_list(list_to_sort, sorting_list)
    print(f"The sorted list based on the sorting list is: {sorted_list}")