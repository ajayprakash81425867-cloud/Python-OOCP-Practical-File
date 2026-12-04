# Program 12: Binary search using iteration
# Author: Ajay

def binary_search(arr, target): 
    low = 0 
    high = len(arr) - 1 
    while low <= high: 
        mid = (low + high) // 2 
        if arr[mid] == target: 
            return mid 
        elif arr[mid] < target: 
            low = mid + 1 
        else: 
            high = mid - 1 
    return -1 

arr = list(map(int, input("Enter the sorted list of numbers separated by space: ").split())) 
target = int(input("Enter the target element to search: ")) 
index = binary_search(arr, target) 

if index != -1: 
    print(f"Element found at index: {index}") 
else: 
    print("Element not found") 