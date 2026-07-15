def main():
    hanoi(10)


def hanoi(n: int, a: str = "A", b: str = "B", c: str = "C") -> None:
    if not n:
        return

    hanoi(n - 1, a, c, b)
    print(a, "->", c)
    hanoi(n - 1, b, a, c)


if __name__ == "__main__":
    main()
