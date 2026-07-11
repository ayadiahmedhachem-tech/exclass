import math

class Calculator:

    def __init__(self):
        self.operations = {
            "+": self.add,
            "-": self.subtract,
            "*": self.multiply,
            "/": self.divide
        }

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b

    def power(self, a, b):
        return a ** b

    def square_root(self, a):
        return math.sqrt(a)

    def logarithm(self, a):
        return math.log(a)

    def add_operation(self, symbol, function):
        self.operations[symbol] = function

    def calculate(self, num1, operator, num2=None):
        if operator == "sqrt":
            return self.square_root(num1)

        elif operator == "log":
            return self.logarithm(num1)

        elif operator in self.operations:
            return self.operations[operator](num1, num2)

        else:
            return "Invalid operation"


calc = Calculator()

calc.add_operation("^", calc.power)

while True:

    operator = input("Enter operation (+, -, *, /, ^, sqrt, log): ")

    if operator == "sqrt" or operator == "log":
        num1 = float(input("Enter a number: "))
        print("Result:", calc.calculate(num1, operator))

    else:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print("Result:", calc.calculate(num1, operator, num2))

    answer = input("Do you want to continue? (yes/no): ")

    if answer == "no":
        break