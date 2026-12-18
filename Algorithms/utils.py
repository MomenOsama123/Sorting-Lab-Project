import random
import time


def generate_input(kind, n, seed=42):
    """Return n integers: 'sorted' (1..n), 'reversed' (n..1) or 'random' (reproducible)."""
    if kind == "sorted":
        return list(range(1, n + 1))
    if kind == "reversed":
        return list(range(n, 0, -1))
    if kind == "random":
        rng = random.Random(None if seed is None else seed + n)
        return [rng.randint(0, 9999) for _ in range(n)]
    raise ValueError(f"Unknown input kind: {kind}")


def collect_benchmark(kinds=("sorted", "reversed", "random"), sizes=(10, 100, 1000), seed=42):
    """Run every algorithm on every (kind, n) and return the results as a list of dicts.

    Each algorithm is wrapped in a small adapter returning (sorted_list, comparisons, note),
    so the loop below has no per-algorithm if/else.
    """
    # Imported here because the algorithm modules import this file (avoids a circular import).
    from Algorithms.Insertion_Sort import InsertionSort
    from Algorithms.Merge_Sort import MergeSort
    from Algorithms.Quick_Sort import QuickSort
    from Algorithms.Counting_Sort import CountingSort
    from Algorithms.Radix_Sort import RadixSort

    # One instance per algorithm, created once (not once per run).
    insertion, merge, quick = InsertionSort(), MergeSort(), QuickSort()
    counting, radix = CountingSort(), RadixSort()

    def comparison_sort(obj):
        def run(arr):
            out, comparisons = obj.sort(arr)
            return out, comparisons, ""
        return run

    def run_counting(arr):
        out = counting.SortArray(arr)
        steps = 2 * len(arr) + max(arr, default=0)          # n + k + n
        return out, 0, f"{steps} steps (n+k)"

    def run_radix(arr):
        out, passes = radix.radix_sort(arr, print_array_after_every_step=False)
        return out, 0, f"{passes} passes"

    algorithms = [
        ("Insertion Sort", comparison_sort(insertion)),
        ("Merge Sort", comparison_sort(merge)),
        ("Quick Sort", comparison_sort(quick)),
        ("Counting Sort", run_counting),
        ("Radix Sort", run_radix),
    ]

    rows = []
    for kind in kinds:
        for n in sizes:
            arr = generate_input(kind, n, seed)       # built once, shared by all algorithms
            expected = sorted(arr)
            for name, run in algorithms:
                start = time.perf_counter()
                out, comparisons, note = run(arr)     # every sort copies its input internally
                ms = (time.perf_counter() - start) * 1000
                rows.append({"algorithm": name, "kind": kind, "n": n,
                             "comparisons": comparisons, "ms": ms,
                             "sorted": out == expected, "note": note})
    return rows


def print_benchmark(rows):
    header = (f"{'Algorithm':<15}{'Input Kind':<12}{'n':<7}{'Comparisons':<13}"
              f"{'Time (ms)':<11}{'Sorted?':<9}{'Notes'}")
    line = "-" * len(header)
    print("\n" + header + "\n" + line)
    previous = None
    for r in rows:
        if previous is not None and (r["kind"], r["n"]) != previous:
            print(line)                                # separator between (kind, n) groups
        previous = (r["kind"], r["n"])
        print(f"{r['algorithm']:<15}{r['kind']:<12}{r['n']:<7}{r['comparisons']:<13}"
              f"{r['ms']:<11.3f}{str(r['sorted']):<9}{r['note']}")


def benchmark_between_Algorithms(**kwargs):
    """Compare all five algorithms in one table (same name as before)."""
    rows = collect_benchmark(**kwargs)
    print_benchmark(rows)
    return rows