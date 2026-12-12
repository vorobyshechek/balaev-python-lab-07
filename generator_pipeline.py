def read_batches(batches):
    """Выдать элементы пакетов в исходном порядке."""
    for batch in batches:
        yield from batch


def above_threshold(values, threshold):
    """Выдать измерения строго выше порога."""
    for value in values:
        if value > threshold:
            yield value


def main():
    batches = [[18, 22], [], [20, 25, 21]]
    stream = above_threshold(read_batches(batches), 20)
    first = next(stream)
    rest = list(stream)
    repeated = list(stream)

    print(f"Первое значение: {first}")
    print(f"Остаток: {rest}")
    print(f"Повторный обход: {repeated}")
    assert (first, rest, repeated) == (22, [25, 21], [])
    assert next(stream, None) is None
    assert next(above_threshold(read_batches([[18], [], [20]]), 20), None) is None


if __name__ == "__main__":
    main()
