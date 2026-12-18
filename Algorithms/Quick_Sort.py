import sys
from Algorithms.utils import generate_input

sys.setrecursionlimit(10**6)

class QuickSort:
    def __init__(self):
        self.comparisons = 0
        
    def sort(self, arr, print_steps=False):
        self.comparisons = 0
        data = arr.copy()
        if len(data) > 1: 
            self._quick_sort(data, 0, len(data) - 1, print_steps)
        return data, self.comparisons
    
    def _quick_sort(self, arr, low, high, print_steps):
        if low < high:
            pivot_index = self._partition(arr, low, high)
            if print_steps:
                print(f"After partition (pivot={arr[pivot_index]} at index {pivot_index}): {arr}")
            self._quick_sort(arr, low, pivot_index - 1, print_steps)
            self._quick_sort(arr, pivot_index + 1, high, print_steps)

    def _partition(self, arr, low, high):
        # Pivot is first element as specified in README
        pivot = arr[low]
        i = low + 1
        for j in range(low + 1, high + 1):
            self.comparisons += 1
            if arr[j] < pivot:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
        arr[low], arr[i - 1] = arr[i - 1], arr[low]
        return i - 1
    
    def benchmark_QuickSort(self):
        print(f"\n{'Algorithm':<15}{'Input Kind':<12}{'n':<8}{'Comparisons':<14}{'Sorted?'}")
        print("-" * 60)
        
        for kind in ["sorted", "reversed", "random"]:
            for n in [10, 100, 1000]:
                arr = generate_input(kind, n)
                sorted_arr, comparisons = self.sort(arr, print_steps=False)
                ok = sorted_arr == sorted(arr)
                print(f"{'Quick Sort':<15}{kind:<12}{n:<8}{comparisons:<14}{ok}")

    def run(self):
        while True:
            print("\n========== QUICK SORT ==========")
            print("1. Run test")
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
                sorted_arr, comparisons = self.sort(arr, print_steps=True)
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
                sorted_arr, comparisons = self.sort(arr, print_steps=True)
                print("Sorted Array:", sorted_arr)
                print("Comparisons:", comparisons)
            elif choice == 3:
                self.benchmark_QuickSort()
            elif choice == 4:
                print("-" * 15, "Back", "-" * 15)
                break
            else:
                print("Invalid Choice!\n")

