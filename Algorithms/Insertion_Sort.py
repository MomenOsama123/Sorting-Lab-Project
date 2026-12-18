import random

def insertion_sort(arr):
    comparisons = 0
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break
        arr[j + 1] = key
    return arr, comparisons

def run_tests():
    rng = random.Random(42)
    print(f'{"Algorithm":<18}{"Input kind":<14}{"n":>6}{"Comparisons":>15}')
    print("-" * 53)
    for n in [10, 100, 1000]:
        sorted_array = list(range(1, n + 1))
        reversed_array = list(range(n, 0, -1))
        if n == 10:
            random_array = [38, 27, 43, 3, 9, 82, 10, 15, 64, 51]
        else:
            random_array = rng.sample(range(1, n + 1), n)
        tests = [
            ("Sorted", sorted_array),
            ("Reversed", reversed_array),
            ("Random", random_array)
        ]

        for kind, arr in tests:
            result, count = insertion_sort(arr.copy())
            print(f'{"Insertion sort":<18}{kind:<14}{n:>6}{count:>15}')
            if n == 10:
                print("Input:", arr)
                print("Output:", result)
                
def main():
    while True:
        print("\n===== Insertion Sort Menu =====")
        print("1. Run required tests")
        print("2. Enter an array")
        print("3. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            run_tests()
        elif choice == "2":
            try:
                arr = list(map(int, input(
                    "Enter integers separated by spaces: "
                ).split()))
                if not arr:
                    print("Enter at least one integer.")
                    continue
                result, count = insertion_sort(arr.copy())
                print("Original array:", arr)
                print("Sorted array:", result)
                print("Comparisons:", count)

            except ValueError:
                print("Please enter integers only.")

        elif choice == "3":
            print("Program ended.")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
