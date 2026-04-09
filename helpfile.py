def adder(*args, **kwargs):
    result = 0

    for i in args:
        result += i

    for value in kwargs.values():
        result += value

    return result