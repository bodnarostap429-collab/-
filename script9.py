import requests

rq = requests
print(requests.__name__)
print(rq.__name__)

intro_list = []

for method in dir(intro_list):
    print(method)

data = "text"
print(hasattr(data, 'reverse'))
print(hasattr(data, 'index'))
print(getattr(data, 'startswith'))
print(getattr(data, 'reverse', None))
print(getattr(data, 'startswith', None))

def first_func():
    pass


print(callable(data))
print(callable(first_func))

class First_class:
    pass

class Second_class(First_class):
    pass

print(issubclass(First_class, Second_class))
print(issubclass(Second_class, First_class))

obj_from_class_2 = Second_class()

print(isinstance(obj_from_class_2, Second_class))
print(isinstance(obj_from_class_2, First_class))


import inspect
import requests

print(inspect.ismodule(requests))

print(inspect.isclass(requests))

print(inspect.isfunction(requests))

print(inspect.getmodule(requests.get))
print(inspect.getmodule(list))


import sys

print(sys.executable)
print(sys.version)
print(sys.platform)
print(sys.argv)