import random
from numbers import Real


def main():
    unsorted = [random.randint(0, 1000) for _ in range(100)]
    sorted = quicksort(unsorted)
    print(sorted)


def is_empty_or_only_has_one_element(collection: list[Real]) -> bool:
    return len(collection) <= 1


def quicksort(collection: list[Real]) -> list[Real]:
    if is_empty_or_only_has_one_element(collection):
        return collection

    length = len(collection)
    pivot = collection[length // 2]

    left, right = [], []
    pivot_count = 0

    left_append = left.append
    right_append = right.append

    for x in collection:
        if x < pivot:
            left_append(x)
        elif x > pivot:
            right_append(x)
        else:
            pivot_count += 1

    return quicksort(left) + [pivot] * pivot_count + quicksort(right)


if __name__ == "__main__":
    main()
