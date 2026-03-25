from colorama import Fore, Style, Back, init

init(autoreset=True)

Fr = Fore
St = Style
Bk = Back

print(Fr.__ne__)
print(St.__ne__)
print(Bk.__ne__)

Fr_colorama_list = []
St_list = []
Bk_list = []


for fore in dir(Fore):
    if not fore.startswith("_"):
        print(getattr(Fore, fore) + fore)

for style in dir(Style):
    if not style.startswith("_"):
        print(getattr(Style, style) + style)

for back in dir(Back):
    if not back.startswith("_"):
        print(getattr(Back, back) + back)

data = "Text"
print(hasattr(data, "fore"))
print(hasattr(data, "style"))
print(hasattr(data, "back"))

print(getattr(data, 'startswith'))
print(getattr(data, 'startswith', None))
print(getattr(data, 'Fore', None))

print(getattr(data, 'startswith'))
print(getattr(data, 'startswith', None))
print(getattr(data, 'Style', None))

print(getattr(data, 'startswith'))
print(getattr(data, 'startswith', None))
print(getattr(data, 'Back', None))

def Fore():
    pass

print(callable(data))
print(callable(Fore))

def Back():
    pass

print(callable(data))
print(callable(Back))

def Style():
    pass

print(callable(data))
print(callable(Style))

from colorama import *

print("коротко про Colorama")
print(Fore.GREEN + "У нього є три функції:")
print(Style.BRIGHT, Fore.RED, Back.BLACK + "1. КОлір міняти (Fore.GREEN + ""Текст)"                " 2. Шрифт міняти (Style.BRIGHT + ""Текст)"                 " 3. Бекграунд міняти (Back.Black + ""Текст)")
print("якщо виводити, ви самі бачите.")