try:
    try:
        print("start code")
        # print(sdfsd)
        print(10 / 0)
        print("No Errors")
    except (NameError, ZeroDivisionError) as error:
        print(error)
except BaseException:
    print('base exception error')
else:
    print("no errors")
finally:
    print("finally")

print('Code after copsule')

def checker(var_1):
    if type(var_1) != str:
        raise TypeError(f"OH NO! YOU ARE SKILL ISSUE!!! Error was in {type(var_1)}, Check Code AND FIX Code and Yourself NOW ")
    else:
        return var_1

first_var = 123
checker(first_var)