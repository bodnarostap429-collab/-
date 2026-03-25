import requests

rq = requests
print(requests.__name__)
print(rq.__name__)

intro_list = []

for method in dir(intro_list):
    print(method)


# hasattr() — дозволяє дізнатись наявність атрибуту чи методу:
data = "text"
print(hasattr(data, 'reverse'))
print(hasattr(data, 'index'))

# getattr() — дозволяє отримати атрибути. Вона приймає три параметри: перший — об'єкт, з якого й мають братися дані, другий — рядок із назвою методу, третій — дані, які треба повернути, якщо шуканого імені немає.
print(getattr(data, 'startswith'))
print(getattr(data, 'startswith', None))
print(getattr(data, 'reverse', None))


# callable() — дозволяє дізнатись, чи можна викликати об'єкт:
def first_func():
    pass

print(callable(data))
print(callable(first_func))

# issubclass() —дозволяє дізнатись, чи спадкується клас від іншого:
class First_class:
    pass


class Second_class(First_class):
    pass

print(issubclass(First_class, Second_class))
print(issubclass(Second_class, First_class))

# isinstance() — дозволяє отримати інформацію про те, чи належить об'єкт певному класу.Якщо клас об'єкта породжений від іншого класу, то об'єкт так само буде належати йому.

obj_from_class_2 = Second_class()

print(isinstance(obj_from_class_2, Second_class))
print(isinstance(obj_from_class_2, First_class))

# Один із методів, який дозволяє проводити інтроспекцію — є inspect. Давайте його розглянемо!
import inspect
import requests

# ismodule() — перевіряє, чи є об'єкт модулем:
print(inspect.ismodule(requests))

# isclass() — перевіряє, чи є об'єкт класом:
print(inspect.isclass(requests))

# isfunction()— перевіряє, чи є об'єкт функцією:
print(inspect.isfunction(requests))

# getmodule()— повертає назву модуля, у якому створено об'єкт:
print(inspect.getmodule(requests.get))
print(inspect.getmodule(list))

# executable — дозволяє дізнатись розташування інтерпретатора Python.
# version — дозволяє дізнатись версію інтерпретатора Python.
# platform — дозволяє дізнатись операційну систему.
# argv — дозволяє отримати інформацію про розміщення модулю.
# modules — дозволяє дізнатись назви всіх імпортований модулів та шляхи до них.

import sys


print(sys.executable)
print(sys.version)
print(sys.platform)
print(sys.argv)


# for module_name, module_path in sys.modules.items():
    # print(module_name, module_path)