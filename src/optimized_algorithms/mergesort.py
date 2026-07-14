import random
from numbers import Real


def main():
    unsorted = [random.randint(0, 1000) for _ in range(100)]
    sorted = mergesort(unsorted)
    print(sorted)


def is_empty_or_only_has_one_element(collection: list[Real]) -> bool:
    return len(collection) <= 1


def merge(left: list[Real], right: list[Real]) -> list[Real]:
    results = []
    results_append = results.append

    while left and right:
        if left[0] < right[0]:
            results_append(left.pop(0))
        else:
            results_append(right.pop(0))

    return results + left + right


def mergesort(collection: list[Real]) -> list[Real]:
    if is_empty_or_only_has_one_element(collection):
        return collection
    middle = len(collection) // 2
    left = mergesort(collection[0:middle])
    right = mergesort(collection[middle:-1])
    return merge(left, right)


if __name__ == "__main__":
    main()
