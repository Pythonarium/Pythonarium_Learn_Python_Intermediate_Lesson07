"""Point 2: Before & After — @timer with @functools.wraps."""

import functools
import time


# BEFORE: copy-pasting timing code inside every function.
def slow_sum_before(n):
    start = time.perf_counter()
    total = sum(range(n))
    elapsed = time.perf_counter() - start
    print(f"slow_sum_before took {elapsed:.4f}s")
    return total


# AFTER: one reusable @timer decorator using @functools.wraps.
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result

    return wrapper


@timer
def compute_sum(n):
    """Return the sum of integers from 0 to n - 1."""
    return sum(range(n))


if __name__ == "__main__":
    print(f"before total = {slow_sum_before(100_000)}")
    print("---")
    total = compute_sum(100_000)
    print(f"after total  = {total}")
    print(f"__name__     = {compute_sum.__name__}")
    print(f"__doc__      = {compute_sum.__doc__}")
