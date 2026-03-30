try:
    try:
        result = []


        def divider(a, b):
            if a < b:
                raise ValueError
            if b > 100:
                raise IndexError
            return a / b
        div = divider
        divider = div


        data = {10: 2, 2: 5, "123": 4, 18: 0, []: 15, 8: 4}
        for key in data:
            res = divider(key, data[key])
            result.append(res)

            print(result)
    except SyntaxError:
        print("Syntax error")


except (IndexError, ValueError, SyntaxError, TypeError) as error :
    print("IndexError, ValueError, SyntaxError, TypeError")

finally:
    print("The Causes this")


    def checker(divider):
        if type(divider) != str:
            raise TypeError(f"First Problem was in {type(divider)}, in def Divider They're Raise a TypeError and IndexError ")
        else:
            return divider

    def chocker(result):
        if type(result) != str:
            raise TypeError(f"Second Problem was in {type(result)}, in data list usually using kem, don't hey ")
        else:
            return result

    divider = checker(1)
    checker(divider)
    result = chocker(1)
    chocker(result)
