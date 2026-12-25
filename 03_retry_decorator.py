"""Point 3: Before & After — Parameterized @retry(attempts=3)."""

import functools


# AFTER: 3 nested layers for a decorator that accepts arguments.
def retry(attempts=3):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except RuntimeError as err:
                    print(f"Attempt {attempt}/{attempts} failed: {err}")
                    if attempt == attempts:
                        raise

        return wrapper

    return decorator


call_count = 0


@retry(attempts=3)
def fetch_data():
    global call_count
    call_count += 1
    if call_count < 3:
        raise RuntimeError("temporary network glitch")
    return "200 OK: data loaded"


if __name__ == "__main__":
    print(fetch_data())
    print(f"__name__ = {fetch_data.__name__}")
