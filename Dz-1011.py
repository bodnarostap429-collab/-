import unittest
import time

from helpfile import adder


class MyTest(unittest.TestCase):

    def check(self, expression, expected):
        start = time.time()

        try:
            result = adder(expression)
            self.assertEqual(result, expected)

            end = time.time()
            print(f"{expression} = {result} | ✅ Правильно | Час: {end - start}")

        except AssertionError:
            end = time.time()
            print(f"{expression} = {result} | ❌ Неправильно | Час: {end - start}")


    def test_one(self):
        self.check("7 - 10", -3)

    def test_two(self):
        self.check("0.001 * 1 / 2", 0.0005)

    def test_three(self):
        self.check("10**3 - 6**3", 784)

    def test_four(self):
        self.check("2 + 2", 4)

    def test_five(self):
        self.check("5 * 5", 25)

    def test_six(self):
        self.check("5 * 10", 50)


if __name__ == "__main__":
    unittest.main()