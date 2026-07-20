from functools import wraps


def shout(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str):
            return result.upper()
        return result

    return wrapper


def positive_only(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, bool) or not isinstance(arg, (int, float)) or arg <= 0:
                raise ValueError("All positional arguments must be positive numbers")
        return func(*args, **kwargs)

    return wrapper


@positive_only
def add_two(x):
    return x + 2


@shout
def add_suffix(value):
    return value + "suffix"


if __name__ == "__main__":
    assert add_two(3) == 5
    assert add_suffix("i") == "ISUFFIX"

    try:
        add_two(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("positive_only should raise ValueError for non-positive input")

    print(add_two(5))
    print(add_suffix("i"))
