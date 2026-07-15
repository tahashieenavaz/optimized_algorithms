from timeit import timeit
from functools import cache


def main():
    print(timeit("fibonacci(200)", number=1000, globals=globals()))
    print(fibonacci(200))


@cache
def fibonacci(n: int) -> int:
    if n < 1:
        raise ValueError(f"Fibonacci input must be greater or equal to one.")
    if n in {1, 2}:
        return 1

    return fibonacci(n - 2) + fibonacci(n - 1)


if __name__ == "__main__":
    main()
