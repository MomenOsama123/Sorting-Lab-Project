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