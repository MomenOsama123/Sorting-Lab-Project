from Algorithms.utils import generate_input


class MergeSort:
    def __init__(self):
        self.comparisons = 0
        self.verbose = False

    def sort(self, arr, verbose=False):
        """Return (sorted_copy, comparisons). Does not modify arr."""
        self.comparisons = 0
        self.verbose = verbose
        result = self.merge_sort(arr.copy())
        return result, self.comparisons

    def merge_sort(self, arr):
        n = len(arr)
        if n <= 1:
            return arr

        mid = n // 2
        left = self.merge_sort(arr[:mid])
        right = self.merge_sort(arr[mid:])

        return self.merge(left, right)

    def merge(self, left, right):
        merged = []
        i = j = 0
        before = self.comparisons

        while i < len(left) and j < len(right):
            self.comparisons += 1
            if left[i] <= right[j]:          #take the left item on ties
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        merged.extend(left[i:])
        merged.extend(right[j:])

        if self.verbose:
            used = self.comparisons - before
            print(f"merge {left} + {right} -> {merged} ({used} comparisons)")

        return merged


    def run_demo(self):
        demo = [38, 27, 43, 3, 9, 82, 10, 15]
        print("\n--- Merge Sort Demo (n = 8) ---")
        print("Input:", demo)
        sorted_arr, comparisons = self.sort(demo, verbose=True)
        print("Sorted:", sorted_arr)
        print("Total comparisons:", comparisons)
        return sorted_arr, comparisons

    def run_test_input(self):
        print("\n--- Merge Sort Test Input (n = 10) ---")
        tests = {
            "sorted":   list(range(1, 11)),
            "reversed": list(range(10, 0, -1)),
            "random":   [38, 27, 43, 3, 9, 82, 10, 15, 64, 51],
        }
        for kind, arr in tests.items():
            sorted_arr, comparisons = self.sort(arr)
            print(f"{kind:<10}{arr} -> {comparisons} comparisons")

    def benchmark_merge(self):
        print(f"\n{'Algorithm':<15}{'Input Kind':<12}{'n':<8}{'Comparisons':<14}{'Sorted?'}")
        print("-" * 60)

        for kind in ["sorted", "reversed", "random"]:
            for n in [10, 100, 1000]:
                arr = generate_input(kind, n)
                sorted_arr, comparisons = self.sort(arr)
                ok = sorted_arr == sorted(arr)
                print(f"{'Merge Sort':<15}{kind:<12}{n:<8}{comparisons:<14}{ok}")


    def run(self):
        while True:
            print("\n========== MERGE SORT ==========")
            print("1. Demo: print every merge (n = 8)")
            print("2. Run test input (three n = 10 arrays)")
            print("3. Run benchmark datasets (n=10, 100, 1000)")
            print("4. Sort a custom array")
            print("5. Back")

            choice = input("Choose an option (1-5): ").strip()

            if choice == "1":
                self.run_demo()
            elif choice == "2":
                self.run_test_input()
            elif choice == "3":
                self.benchmark_merge()
            elif choice == "4":
                raw = input("Enter numbers separated by spaces: ")
                arr = [int(x) for x in raw.split()]
                sorted_arr, comparisons = self.sort(arr, verbose=True)
                print("Sorted:", sorted_arr)
                print("Comparisons:", comparisons)
            elif choice == "5":
                break
            else:
                print("Invalid choice.")