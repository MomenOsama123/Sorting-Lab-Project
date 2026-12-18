from Algorithms.Insertion_Sort import InsertionSort
from Algorithms.Merge_Sort import MergeSort
from Algorithms.Quick_Sort import QuickSort
from Algorithms.Counting_Sort import CountingSort
from Algorithms.Radix_Sort import RadixSort

print("Our Starting Point")

insertion_sort = InsertionSort()
merge_sort = MergeSort()
quick_sort = QuickSort()
counting_sort = CountingSort()
radix_sort = RadixSort()

while True:
    print("\nChoose an algorithm to run:")
    print("1. Insertion Sort")
    print("2. Merge Sort")
    print("3. Quick Sort")
    print("4. Counting Sort")
    print("5. Radix Sort")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ").strip()

    if choice == '1':
        insertion_sort.run()
    elif choice == '2':
        merge_sort.run()
    elif choice == '3':
        quick_sort.run()
    elif choice == '4':
        counting_sort.run()
    elif choice == '5':
        radix_sort.run()
    elif choice == '6':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")