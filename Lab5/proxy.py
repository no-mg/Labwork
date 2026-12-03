#калькулятор
from abc import ABC, abstractmethod
class Calculator(ABC):
    @abstractmethod
    def div(self, a, b):
        pass

#калькулятор, котрый делает работу
class RealCalculator(Calculator):
    def __init__(self):
        self.calls = 0  # сколько раз реально считали

    def div(self, a, b):
        if b == 0:
             return "Деление на ноль(("
        self.calls += 1
        return a / b

# чтобы не считать повторно использует кэш
class CachedCalculator(Calculator):
    def __init__(self, real):
        self.real = real
        self.memory = {}

    def div(self, a, b):
        key = f"{a}/{b}" # ключ помогает запомнить
        if key not in self.memory:
            self.memory[key] = self.real.div(a, b)
        else:
            print(f"{a} / {b} уже было посчитано\n")
        return self.memory[key]




real = RealCalculator()
calc = CachedCalculator(real)

for a, b in [(3, 4), (5, 10), (3, 0), (5, 10), (7, 2), (3, 0)]:
    print(f"{a} / {b} = {calc.div(a, b)}")

print("Настоящих вычислений", real.calls)