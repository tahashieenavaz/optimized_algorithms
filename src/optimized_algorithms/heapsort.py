import random
from numbers import Real


def main():
    unsorted = [random.randint(0, 1000) for _ in range(100)]
    sorted = heapsort(unsorted)
    print(sorted)


def heapsort(collection: list[Real]):
    n = len(collection)

    def heapify(n: Real, i: Real):
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and collection[left] > collection[largest]:
            largest = left

        if right < n and collection[right] > collection[largest]:
            largest = right

        if largest != i:
            collection[i], collection[largest] = collection[largest], collection[i]
            heapify(n, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    for i in range(n - 1, 0, -1):
        collection[i], collection[0] = collection[0], collection[i]
        heapify(i, 0)

    return collection


if __name__ == "__main__":
    main()
