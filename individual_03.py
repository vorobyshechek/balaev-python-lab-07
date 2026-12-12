def geometric(start, factor, count):
    """Выдать count членов геометрической прогрессии."""
    for arg in (start, factor, count):
        if not isinstance(arg, int) or isinstance(arg, bool):
            yield None
            return
    if count < 0:
        yield None
        return
    value = start
    for _ in range(count):
        yield value
        value *= factor


def main():
    cases = [(2, -3, 4), (1, 0, 3), (5, 2, 0),
             (3, 1, 1), (1, 2, -1), (True, 3, 2)]
    for args in cases:
        print(args, list(geometric(*args)))


if __name__ == "__main__":
    main()

