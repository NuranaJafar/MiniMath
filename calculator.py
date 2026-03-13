# calculator.py
import math

class Calculator:
    def __init__(self):
        self.result = 0
        self.memory = 0
        self.last_operation = None
        
    def add(self, a, b):
        self.result = a + b
        self.last_operation = f"{a} + {b} = {self.result}"
        return self.result
    
    def subtract(self, a, b):
        self.result = a - b
        self.last_operation = f"{a} - {b} = {self.result}"
        return self.result
    
    def multiply(self, a, b):
        self.result = a * b
        self.last_operation = f"{a} × {b} = {self.result}"
        return self.result
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Sıfıra bölünemez!")
        self.result = a / b
        self.last_operation = f"{a} ÷ {b} = {self.result}"
        return self.result
    
    def power(self, a, b):
        self.result = a ** b
        self.last_operation = f"{a} ^ {b} = {self.result}"
        return self.result
    
    def square_root(self, a):
        if a < 0:
            raise ValueError("Negatif sayının karekökü alınamaz!")
        self.result = math.sqrt(a)
        self.last_operation = f"√{a} = {self.result}"
        return self.result
    
    def percentage(self, a, b):
        self.result = (a * b) / 100
        self.last_operation = f"%{b} of {a} = {self.result}"
        return self.result
    
    def factorial(self, a):
        if a < 0:
            raise ValueError("Negatif sayının faktöriyeli yoktur!")
        self.result = math.factorial(int(a))
        self.last_operation = f"{a}! = {self.result}"
        return self.result
    
    def sin(self, a):
        self.result = math.sin(math.radians(a))
        self.last_operation = f"sin({a}°) = {self.result:.4f}"
        return self.result
    
    def cos(self, a):
        self.result = math.cos(math.radians(a))
        self.last_operation = f"cos({a}°) = {self.result:.4f}"
        return self.result
    
    def tan(self, a):
        self.result = math.tan(math.radians(a))
        self.last_operation = f"tan({a}°) = {self.result:.4f}"
        return self.result
    
    def log(self, a, base=10):
        if a <= 0:
            raise ValueError("Logaritma için pozitif sayı giriniz!")
        self.result = math.log(a, base)
        self.last_operation = f"log_{base}({a}) = {self.result:.4f}"
        return self.result
    
    def memory_store(self, value):
        self.memory = value
        return self.memory
    
    def memory_recall(self):
        return self.memory
    
    def memory_clear(self):
        self.memory = 0
        return self.memory