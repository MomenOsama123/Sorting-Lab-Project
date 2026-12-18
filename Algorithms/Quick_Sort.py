import sys
from Algorithms.utils import generate_input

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
        # Recurse only on the smaller partition and iterate over the larger one.
        # This reduces the recursion-stack depth to O(log n) while preserving
        # the same sorting and printing behaviour.
        while low < high:
            pivot_index = self._partition(arr, low, high)
            if print_steps:
                print(f"After partition (pivot={arr[pivot_index]} at index {pivot_index}): {arr}")

            if pivot_index - low < high - pivot_index:
                self._quick_sort(arr, low, pivot_index - 1, print_steps)
                low = pivot_index + 1
            else:
                self._quick_sort(arr, pivot_index + 1, high, print_steps)
                high = pivot_index - 1

    def _partition(self, arr, low, high):
        # Median-of-three selects a more balanced pivot for sorted/reversed
        # input and avoids the first-element worst case of the original version.
        mid = low + (high - low) // 2
        if arr[mid] < arr[low]:
            arr[low], arr[mid] = arr[mid], arr[low]
        if arr[high] < arr[low]:
            arr[low], arr[high] = arr[high], arr[low]
        if arr[mid] < arr[high]:
            arr[mid], arr[high] = arr[high], arr[mid]

        pivot = arr[high]
        i = low
        for j in range(low, high):
            self.comparisons += 1
            if arr[j] < pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[i], arr[high] = arr[high], arr[i]
        return i
    
    def benchmark_QuickSort(self):
        print(f"\n{'Algorithm':<15}{'Input Kind':<12}{'n':<8}{'Passes':<10}{'Sorted?'}")
        print("-" * 60)
        
        for kind in ["sorted", "reversed", "random"]:
            for n in [10, 100, 1000]:
                arr = generate_input(kind, n)
                sorted_arr, passes = self.sort(arr, print_steps=False)
                ok = sorted_arr == sorted(arr)
                print(f"{'Quick Sort':<15}{kind:<12}{n:<8}{passes:<10}{ok}")

    
    
    
    def run(self):
        while True:
            print("\n1. Run test")
            print("2. Sort a custom array")
            print("3. Run benchmark datasets (n=10, 100, 1000)")
            print("4. Back\n")

            try:
                choice = int(input("Choose an option (1-4): "))
            except ValueError:
                print("Invalid Choice!\n")
                continue

            if choice == 1:
                arr = [7, 9, 4, 4, 3, 0, 2, 1, 2, 20]
                sorted_arr, comparisons = self.sort(arr)
                print("\nArray:            ", arr)
                print("Sorted Array:     ", sorted_arr)
                
                print("Comparisons:      ", comparisons)
                
            elif choice == 2:
                raw = input("\nEnter numbers separated by spaces: ")
                try:
                    arr = [int(x) for x in raw.split()]
                except ValueError:
                    print("Please enter integers separated by spaces.\n")
                    continue
                sorted_arr, comparisons = self.sort(arr)
                print("Sorted Array:", sorted_arr)
                print("Comparisons:", comparisons)
            elif choice == 3:
                for size in (10, 100, 1000):
                    arr = [(i * 37) % size for i in range(size)]
                    self.benchmark_QuickSort()
            elif choice == 4:
                print("-"*15,"Mo' was here","-"*15)
                break
            else:
                print("Invalid Choice!\n")

