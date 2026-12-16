import sys

sys.setrecursionlimit(10**6)

class QuickSort:
    def __init__(self):
        self.comparisons = 0
        
    def sort(self , arr ,print_steps = False):
        self.comparisons = 0
        data = arr.copy()
        if len(data)> 1: 
            self._quick_sort(data, 0, len(data) - 1, print_steps)
        return data, self.comparisons
    
    def _quick_sort(self, arr, low, high, print_steps):
        if low < high:
            pivot_index = self._partition(arr, low , high)
            if print_steps:
                print(f"After partition (pivot={arr[pivot_index]} at index {pivot_index}): {arr}")
            self._quick_sort(arr, low, pivot_index - 1, print_steps)
            self._quick_sort(arr, pivot_index + 1, high, print_steps)
            
    def _partition(self , arr , low , high):
        pivot = arr[low]
        i = low+1 
        for j in range(low +1 , high + 1):
            self.comparisons += 1
            if arr[j] < pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[low], arr[i - 1] = arr[i - 1], arr[low]
        return i - 1
    
    def run(self):
        print("Quick Sort Algorithm")
        arr = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print_steps = input("Do you want to print the steps? (y/n): ").lower() == 'y'
        sorted_arr, comparisons = self.sort(arr, print_steps)
        print(f"Sorted array: {sorted_arr}")
        print(f"Total comparisons made: {comparisons}")