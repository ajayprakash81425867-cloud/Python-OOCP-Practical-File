# Program 14: Selection sort using recursion
# Author: Ajay

def selection_sort(arr, start=0): 
    if start == len(arr): 
        return arr 
    min_index = start 
    for i in range(start+1, len(arr)): 
        if arr[i] < arr[min_index]: 
            min_index = i 
    arr[start], arr[min_index] = arr[min_index], arr[start] 
    return selection_sort(arr, start+1) 

arr = [64, 34, 5, 12, 22, 11, 90] 
sorted_arr = selection_sort(arr) 
print("Sorted array is:", sorted_arr) 