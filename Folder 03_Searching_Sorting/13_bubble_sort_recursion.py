# Program 13: Bubble sort using recursion
# Author: Ajay

def bubble_sort(arr, n=None): 
    if n is None: 
        n = len(arr) 
    if n == 1: 
        return arr 
    for i in range(n-1): 
        if arr[i] > arr[i+1]: 
            arr[i], arr[i+1] = arr[i+1], arr[i] 
    return bubble_sort(arr, n-1) 

arr = [64, 34, 5, 12, 22, 11, 90] 
sorted_arr = bubble_sort(arr) 
print("Sorted array is:", sorted_arr) 