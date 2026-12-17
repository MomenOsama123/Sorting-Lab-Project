import random

def generate_input(kind, n):
    if kind == "sorted":
        return list(range(1, n + 1))
    elif kind == "reversed":
        return list(range(n, 0, -1))
    elif kind == "random":
        return [random.randint(0, 9999) for _ in range(n)]
    else:
        raise ValueError("Unknown input kind")

class RadixSort:
    def __init__(self):
        print("Radix Sort Algorithm Initialized")

    
    def counting_sort_by_digit(self, arr, exp):
        n = len(arr)
        output = [0] * n
        count = [0] * 10  # digits 0-9

        # Step 1: count occurrences of each digit
        for num in arr:
            digit = (num // exp) % 10
            count[digit] += 1

        # Step 2: cumulative sum 
        for i in range(1, 10):
            count[i] += count[i - 1]

        # Step 3: build output array 
        for i in range(n - 1, -1, -1):
            digit = (arr[i] // exp) % 10
            output[count[digit] - 1] = arr[i]
            count[digit] -= 1

        return output


    def radix_sort(self, arr, print_array_after_every_step=True):
        if not arr:
            return arr, 0

        arr = arr.copy()
        max_val = max(arr)
        exp = 1
        passes = 0

        while max_val // exp > 0:
            arr = self.counting_sort_by_digit(arr, exp)
            passes += 1
            if print_array_after_every_step:
                print(f"Pass {passes} (exp={exp}): {arr}")
            exp *= 10

        return arr, passes

    
    def run_test_input(self):
        A = [170, 45, 75, 90, 802, 24, 2, 66]
        print("\n--- Radix Sort Test Input ---")
        print("Input:", A)

        sorted_arr, passes = self.radix_sort(A, print_array_after_every_step=True)

        print("Sorted:", sorted_arr)
        print(f"Total passes: {passes} (max value = {max(A)} has {len(str(max(A)))} digits)")
        
        return sorted_arr, passes

    def benchmark_radix(self):
        print(f"\n{'Algorithm':<15}{'Input Kind':<12}{'n':<8}{'Passes':<10}{'Sorted?'}")
        print("-" * 60)
        
        for kind in ["sorted", "reversed", "random"]:
            for n in [10, 100, 1000]:
                arr = generate_input(kind, n)
                sorted_arr, passes = self.radix_sort(arr, print_array_after_every_step=False)
                ok = sorted_arr == sorted(arr)
                print(f"{'Radix Sort':<15}{kind:<12}{n:<8}{passes:<10}{ok}")

    
    def run(self):
        print("\n========== RADIX SORT ==========")
        print("1. Run test input ")
        print("2. Sort a custom array")
        print("3. Run benchmark datasets (n=10, 100, 1000)")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            self.run_test_input()
        elif choice == "2":
            raw = input("Enter numbers separated by spaces: ")
            arr = [int(x) for x in raw.split()]
            sorted_arr, passes = self.radix_sort(arr, print_array_after_every_step=True)
            print("Sorted:", sorted_arr)
            print("Passes:", passes)
        elif choice == "3":
            self.benchmark_radix()
        else:
            print("Invalid choice.")


    

