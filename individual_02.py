from functools import wraps


def ordered(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if result is None:
            return None
        return sorted(result)

    return wrapper


@ordered
def get_list(text):
    """Прочитать целые числа из строки."""
    if not isinstance(text, str):
        return None
    try:
        return list(map(int, text.split()))
    except ValueError:
        return None


def main():
    print(get_list("3 1 3"))
    print(get_list(text="-1 -5"))
    print(get_list(""))
    print(get_list("1 a"))
    print(get_list(None))
    assert get_list.__name__ == "get_list"
    assert get_list.__doc__ == get_list.__wrapped__.__doc__
    assert isinstance(get_list("0"), list)


if __name__ == "__main__":
    main()

