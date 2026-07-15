from typing import Any


def main():
    numbers = [1, 2, 3, 4, 5, 6, 7]
    print(linear_search(numbers, 4))
    print(linear_search(numbers, 10))


def linear_search(haystack: list[Any], needle: Any, *, cpython: bool = True) -> int:
    if cpython:
        return cpython_linear_search(haystack, needle)
    for i in range(len(haystack)):
        if haystack[i] == needle:
            return i
    return -1


def cpython_linear_search(haystack: list[Any], needle: Any) -> int:
    try:
        return haystack.index(needle)
    except ValueError:
        return -1


if __name__ == "__main__":
    main()
