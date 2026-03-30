from colorama import Fore

my_list = ['Hello', 'Worlsd', 'How', 'Are', "you?", 6, 7, 8, 9]
iterator = iter(my_list)
print(iterator)
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))

my_list = ['Hello', 'Worlsd', 'How', 'Are', "you?", 6, 7, 8, 9, 10]
iterator = iter(my_list)
for elem in iterator:
    print(elem)

def raise_to_the_Degrees(number, max_degree):
    i=0
    for _ in range(max_degree):
        yield number**i
        i+=1

# res = raise_to_the_Degrees(1245649301864, 1000)
# print(res)
# for _ in res:
#    print(_)

def create_message():
    text = "Hiya!"

def outer():
    x = 10
    def inner():
        return x
    return inner

fn = outer()

print(fn)

def checker(*exc_types):
    def checker(func):
        def checker(*args, **kwargs):
             try:
                result = function(*args, **kwargs)
            except Exception as exc:
                print(f"We have problems {exc}")
            else:
                print(Fore.RED +f"No problems. Result - {result}")
            return checker
@checker(NameError, TypeError, SyntaxError)