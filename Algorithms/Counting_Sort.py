from Algorithms.utils import generate_input

class CountingSort:
    def __init__(self):
        pass

    # Count the occurrences of each element in the input array
    def Counting(self, arr):
        if not arr:
            return []
        
        maxNum = max(arr)
        Count = [0] * (maxNum + 1)
        
        for el in arr:
            Count[el] += 1
        
        return Count

    # Compute the prefix sum of the count array
    def PrefixSum(self, arr):
        Count = self.Counting(arr)
        prefixSum = Count.copy()

        for el in range(1, len(Count)):
            prefixSum[el] += prefixSum[el - 1]
        
        return prefixSum

    # Compute the sorted array using the count and prefix sum arrays
    def SortArray(self, arr):
        if not arr:
            return []
        if any(x < 0 for x in arr):
            raise ValueError("Counting Sort supports non-negative integers only.")
            
        prefixSum = self.PrefixSum(arr)
        sortedArray = [0] * len(arr)

        for i in range(len(arr) - 1, -1, -1):
            el = arr[i]                 # Get the value of the current element
            temp = prefixSum[el] - 1    # Get the index of the current element in the sorted array
            sortedArray[temp] = el
            prefixSum[el] -= 1          # Decrement the count of the current element
        return sortedArray
    
    def benchmark_counting(self):
        print(f"\n{'Algorithm':<15}{'Input Kind':<12}{'n':<8}{'Comparisons':<14}{'Big O':<10}{'Sorted?'}")
        print("-" * 60)

        for kind in ["sorted", "reversed", "random"]:
            for n in [10, 100, 1000]:
                arr = generate_input(kind, n)
                sorted_arr = self.SortArray(arr)
                k = max(arr) if arr else 0
                ok = sorted_arr == sorted(arr)
                print(f"{'Counting Sort':<15}{kind:<12}{n:<8}{'N/A':<14}{f'O({n}+{k})':<10}{ok}")

    def run(self):
        while True:
            print("\n========== COUNTING SORT ==========")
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
                arr = [4, 1, 3, 4, 0, 2, 1, 4]
                print("\nArray:            ", arr)
                print("Count Array:      ", self.Counting(arr))
                print("Prefix Sum Array: ", self.PrefixSum(arr))
                print("Sorted Array:     ", self.SortArray(arr))
            elif choice == 2:
                raw = input("\nEnter non-negative numbers separated by spaces: ")
                try:
                    arr = [int(x) for x in raw.split()]
                    if any(x < 0 for x in arr):
                        print("Counting Sort supports non-negative integers only.\n")
                        continue
                except ValueError:
                    print("Please enter integers separated by spaces.\n")
                    continue
                print("Sorted Array:", self.SortArray(arr))
            elif choice == 3:
                self.benchmark_counting()
            elif choice == 4:
                print("-" * 15, "Back", "-" * 15)
                break
            else:
                print("Invalid Choice!\n")

