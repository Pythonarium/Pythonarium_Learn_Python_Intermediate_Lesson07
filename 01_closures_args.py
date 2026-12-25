"""Point 1: Closures and *args / **kwargs."""


def make_multiplier(factor):
    # Inner function remembers `factor` even after outer finishes.
    def multiply(number):
        return number * factor

    return multiply


def show_call(*args, **kwargs):
    print(f"positional args: {args}")
    print(f"keyword kwargs:  {kwargs}")


if __name__ == "__main__":
    double = make_multiplier(2)
    triple = make_multiplier(3)
    print(f"double(7) = {double(7)}")
    print(f"triple(7) = {triple(7)}")

    print("---")
    show_call()
    show_call(10, 20, mode="fast", debug=True)
