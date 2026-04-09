import unittest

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
Res2 = input("")
print("Ви ввели:", Res2)
result = float(Res2)
print("Результат:", result)
if result == res2:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Шикарно! Тоді скільки буде 69 - 100 / 31")
Res3 = input("")
print("Ви ввели:", Res3)
result = float(Res3)
print("Результат:", result)
if result == res3:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Ого, ви уже шикарно розв'язуєте. Тоді 40² * 0 ")
Res4 = input("")
print("Ви ввели:", Res4)
result = float(Res4)
print("Результат:", result)
if result == res4:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Окей... 5х / 10 = 500 (рівняння) ")
Res5 = input("")
print("Ви ввели:", Res5)
result = float(Res5)
print("Результат:", result)
if result == res5:
    print("Чудово")
else:
    raise SyntaxError("вибачте, але воно не так розв'язується")

print("Ох ти жжж.... найбільше натуральне число ")
Res6 = input("")
print("Ви ввели:", Res6)
result = float(Res6)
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

class MyTestCase(unittest.TestCase):
    def test_args(self):
        self.assertEqual(adder(int(Res5)), res5)

    def test_args2(self):
        self.assertEqual(adder(int(Res5)), res5)

    def test_kwargs(self):
        self.assertEqual(adder(int(Res5)), res5)

    def test_args3(self):
        self.assertEqual(adder(int(Res5)), res5)

    def test_args4(self):
        self.assertEqual(adder(int(Res5)), res5)

    def test_kwargs2(self):
        self.assertEqual(adder(int(Res5)), res5)

if __name__ =="__main__":
    unittest.main()

import time


end = time.time()
elapsed_time = end - start
print("Вітаю!")
print(f"Ви пройшли це за {elapsed_time}")