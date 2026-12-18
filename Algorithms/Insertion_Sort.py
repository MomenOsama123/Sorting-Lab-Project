from Algorithms.utils import generate_input


class InsertionSort:
    def __init__(self):
        self.comparisons = 0

    def sort(self, arr, print_steps=False):
        self.comparisons = 0
        data = arr.copy()
        for i in range(1, len(data)):
            key = data[i]
            j = i - 1
            while j >= 0:
                self.comparisons += 1
                if data[j] > key:
                    data[j + 1] = data[j]
                    j -= 1
                else:
                    break
            data[j + 1] = key
            if print_steps:
                print(f"After inserting {key} at index {j + 1}: {data}")
        return data, self.comparisons

    def run_test_input(self):
        print("\n--- Insertion Sort Test Input (n = 10) ---")
        tests = {
            "sorted":   list(range(1, 11)),
            "reversed": list(range(10, 0, -1)),
            "random":   generate_input("random", 10),
        }
        for kind, arr in tests.items():
            sorted_arr, comparisons = self.sort(arr)
            print(f"{kind:<10}{arr} -> Sorted: {sorted_arr} ({comparisons} comparisons)")

    def benchmark_InsertionSort(self):
        print(f"\n{'Algorithm':<15}{'Input Kind':<12}{'n':<8}{'Comparisons':<12}{'Sorted?'}")
        print("-" * 65)

        for kind in ["sorted", "reversed", "random"]:
            for n in [10, 100, 1000]:
                arr = generate_input(kind, n)
                sorted_arr, comparisons = self.sort(arr)
                ok = sorted_arr == sorted(arr)
                print(f"{'Insertion Sort':<15}{kind:<12}{n:<8}{comparisons:<12}{ok}")

    def run(self):
        while True:
            print("\n========== INSERTION SORT ==========")
            print("1. Run test input (three n = 10 arrays)")
            print("2. Sort a custom array")
            print("3. Run benchmark datasets (n=10, 100, 1000)")
            print("4. Back\n")

            try:
                choice = int(input("Choose an option (1-4): "))
            except ValueError:
                print("Invalid Choice!\n")
                continue

            if choice == 1:
                self.run_test_input()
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
                self.benchmark_InsertionSort()
            elif choice == 4:
                print("-" * 15, "Back", "-" * 15)
                break
            else:
                print("Invalid Choice!\n")
