from itertools import tee, chain, zip_longest


def main():
    print(pairwise_offset([1, 2, 3, 4, 5, 6], offset=2))


def pairwise_offset(
    sequence, fillvalue: str = "*", offset: int = 0, as_zip: bool = False
):
    adam, eve = tee(sequence, 2)
    zipped = zip_longest(adam, chain(fillvalue * offset, eve), fillvalue=fillvalue)
    if as_zip:
        return zipped
    return list(zipped)


if __name__ == "__main__":
    main()
