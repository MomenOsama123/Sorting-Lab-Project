# Sorting Lab Project (Project 01)

A modular Python application that implements, traces, and benchmarks **five classic sorting algorithms** on identical datasets to compare empirical operation counts against theoretical time complexities.

Developed as part of the **Algorithm Design (Sections 1–8)** team projects at **Alexandria University — Faculty of Computers and Data Science**.

---

## 📌 Project Overview

This project fulfills the **Sorting Lab** specification by combining comparison-based and non-comparison-based sorting algorithms into a single unified CLI menu:
- Runs all algorithms on **copies** of the same input array so every sort starts from identical data.
- Counts **comparisons** for comparison sorts (Insertion, Merge, Quick) and prints step-by-step internal arrays for linear-time sorts (Counting, Radix).
- Supports **live custom inputs** for Defence Day verification and generates a **results table** across `n = 10, 100, 1000` for sorted, reversed, and random arrays.

---

## 🗂️ Repository Structure

```text
Sorting-Lab-Project/
├── Algorithms/
│   ├── Insertion_Sort.py   # Member 1: Insertion Sort with comparison counter
│   ├── Merge_Sort.py       # Member 2: Merge Sort (mid = n // 2, left on ties)
│   ├── Quick_Sort.py       # Member 3: Quick Sort (pivot = first element)
│   ├── Counting_Sort.py    # Member 4: Counting Sort (prints c, s, and B)
│   ├── Radix_Sort.py       # Member 5: LSD Radix Sort (prints each digit pass)
│   └── utils.py            # Shared helper utilities
├── app.py                  # Main menu driver & benchmark runner
└── README.md               # Project documentation
```

---

## ⚙️ Implemented Algorithms

| # | Algorithm | File | Key Specification & Defence Focus | Theoretical Complexity |
| :- | :--- | :--- | :--- | :--- |
| **01** | **Insertion Sort** | `Algorithms/Insertion_Sort.py` | Tracks comparisons on sorted (`1...n`) and reversed (`n...1`) inputs at `n=10` and `n=1000`. | Best: $\Theta(n)$ (`n - 1`)<br>Worst: $\Theta(n^2)$ (`n(n-1)/2`) |
| **02** | **Merge Sort** | `Algorithms/Merge_Sort.py` | Splits at `mid = n // 2` and takes the **left element on ties**. Prints each merge step at `n=8`. | $\Theta(n \log n)$ all cases<br>$T(n) = 2T(n/2) + \Theta(n)$ |
| **03** | **Quick Sort** | `Algorithms/Quick_Sort.py` | Uses **first element as pivot** (`arr[low]`). Prints the full array after every partition. Includes `sys.setrecursionlimit` for sorted/reversed `n=1000`. | Avg: $\Theta(n \log n)$<br>Worst: $\Theta(n^2)$ |
| **04** | **Counting Sort** | `Algorithms/Counting_Sort.py` | Prints the count array `c`, running sum `s`, and stable output array `B`. | $O(n + k)$ time<br>$O(n + k)$ space |
| **05** | **Radix Sort (LSD)** | `Algorithms/Radix_Sort.py` | Uses stable Counting Sort per digit pass and prints the array after every pass. | $O(d(n + b))$ time<br>$O(n + b)$ space |

---

## 🚀 How to Run

### Prerequisites
- Python 3.10+ (no external dependencies required)

### Steps
1. Clone the repository:
   ```bash
   git clone [https://github.com/MomenOsama123/Sorting-Lab-Project.git](https://github.com/MomenOsama123/Sorting-Lab-Project.git)
   cd Sorting-Lab-Project
   ```
2. Run the main menu:
   ```bash
   python app.py
   ```
3. Choose an algorithm to view its step-by-step trace on the project test input, enter a custom array, or run the full benchmark table.

---

## 🧪 Official Test Inputs

| Algorithm(s) | Test Input | Expected Output / Trace Requirement |
| :--- | :--- | :--- |
| **Insertion & Merge** (`n=10`) | `1...10` (sorted), `10...1` (reversed), `[38, 27, 43, 3, 9, 82, 10, 15, 64, 51]` | Exact comparison counts; Merge prints each merge step |
| **Insertion** (`n=1000`) | `1...1000` (sorted) & `1000...1` (reversed) | `999` (sorted) and `499,500` (reversed) comparisons |
| **Counting Sort** (`k=4`) | `[4, 1, 3, 4, 0, 2, 1, 4]` | `c = [1, 2, 1, 1, 3]`, `s = [1, 3, 4, 5, 8]`, `B = [0, 1, 1, 2, 3, 4, 4, 4]` |
| **Radix Sort (LSD)** | `[170, 45, 75, 90, 802, 24, 2, 66]` | 3 passes: units → tens → hundreds |

---

## 🧹 Recommended `.gitignore`

To keep Python cache files out of the repository, add a `.gitignore` file with:
```text
__pycache__/
*.py[cod]
```

---

## 👥 Team Members & Ownership

| Member | Assigned Algorithm | File |
| :--- | :--- | :--- |
| *[Yassine Ali]* | Insertion Sort | `Algorithms/Insertion_Sort.py` |
| *[Youssef Ramadan]* | Merge Sort | `Algorithms/Merge_Sort.py` |
| *[Mo'men Osama]* | Quick Sort | `Algorithms/Quick_Sort.py` |
| *[Marwan Ehab]* | Counting Sort | `Algorithms/Counting_Sort.py` |
| *[Marwan Ahmed]* | Radix Sort (LSD) | `Algorithms/Radix_Sort.py` |

---

## 📄 Course Information
- **University:** Alexandria University
- **Faculty:** Faculty of Computers and Data Science
- **Course:** Algorithm Design (Sections 1–8)
