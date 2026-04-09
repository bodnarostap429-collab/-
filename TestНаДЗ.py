import time

from helpfile import *

start = time.time()

res1 = adder(25)
res2 = adder(1)
res3 = adder(-1)
res4 = adder(0)
res5 = adder(1000)
res6 = adder(9)



print("скільки буде 5*5?")
Res = input("")
print("Ви ввели:", Res)
result = float(Res)
print("Результат:", result)
if result == res1:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")


print("Дуже добре, найменше натуральне число? ")
Res = input("")
print("Ви ввели:", Res)
result = float(Res)
print("Результат:", result)
if result == res2:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Шикарно! Тоді скільки буде 69 - 100 / 31")
Res = input("")
print("Ви ввели:", Res)
result = float(Res)
print("Результат:", result)
if result == res3:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Ого, ви уже шикарно розв'язуєте. Тоді 40² * 0 ")
Res = input("")
print("Ви ввели:", Res)
result = float(Res)
print("Результат:", result)
if result == res4:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Окей... 5х / 10 = 500 (рівняння) ")
Res = input("")
print("Ви ввели:", Res)
result = float(Res)
print("Результат:", result)
if result == res5:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Ох ти жжж.... найбільше натуральне число ")
Res = input("")
print("Ви ввели:", Res)
result = float(Res)
print("Результат:", result)
if result == res6:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

import time


end = time.time()
elapsed_time = end - start
print("Вітаю!")
print(f"Ви пройшли це за {elapsed_time}")