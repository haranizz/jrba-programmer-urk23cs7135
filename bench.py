
import random
import time

from algorithms import binary_search


def benchmark():
    sizes = [1000, 10000, 100000, 1000000]
    lookups = 500

    print("n\t\tList Search\tBinary Search\tSet Search")

    for n in sizes:
        numbers = list(range(n))
        number_set = set(numbers)

        targets = [random.randrange(n) for _ in range(lookups)]

        start = time.perf_counter()
        for target in targets:
            target in numbers
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(numbers, target)
        binary_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            target in number_set
        set_time = time.perf_counter() - start

        print(
            f"{n}\t\t"
            f"{list_time:.6f}s\t"
            f"{binary_time:.6f}s\t"
            f"{set_time:.6f}s"
        )


if __name__ == "__main__":
    benchmark()
