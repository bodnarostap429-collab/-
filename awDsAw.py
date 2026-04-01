from colorama import Fore

def checker(*exc_types):
    def decorator(function):
        def wrapper(*args, **kwargs):
            try:
                result = function(*args, **kwargs)
                return result

            except ZeroDivisionError:
                raise TypeError(Fore.RED + "Не можна ділити на 0!")

            except (NameError, SyntaxError):
                raise TypeError(Fore.RED + "Використовуй тільки числа!")

            except exc_types as e:
                raise TypeError(Fore.RED + f"Інша помилка: {e}")

        return wrapper
    return decorator

@checker(Exception)
def calculate(expression):
    return eval(expression)


print("Вітаю вас, Введіть вираз на низу: ")
Res = input("")
print("Ви ввели:", Res)
result = eval(Res)
if Res == int:
    raise TypeError(Fore.GREEN + f"U Should Use only Numbers, Only:  {result}")
print("Результат:", result)