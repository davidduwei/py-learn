# 类方法和静态方法

class MathUtils:
    """数学工具类"""
    
    # 类属性
    pi = 3.14159
    
    def __init__(self, value):
        self.value = value
    
    # 实例方法
    def add(self, other):
        return self.value + other
    
    # 类方法 (使用@classmethod装饰器)
    @classmethod
    def circle_area(cls, radius):
        return cls.pi * radius * radius
    
    # 静态方法 (使用@staticmethod装饰器)
    @staticmethod
    def add_numbers(a, b):
        return a + b

# 使用实例方法
math_instance = MathUtils(5)
print(f"Instance method result: {math_instance.add(3)}")

# 使用类方法
print(f"Circle area (radius=5): {MathUtils.circle_area(5)}")

# 使用静态方法
print(f"Sum of 10 and 20: {MathUtils.add_numbers(10, 20)}")

# 也可以通过实例访问类方法和静态方法
print(f"Circle area via instance: {math_instance.circle_area(3)}")
print(f"Sum via instance: {math_instance.add_numbers(5, 7)}")

# 类方法可以访问和修改类属性
class Counter:
    """计数器类"""
    count = 0
    
    @classmethod
    def increment(cls):
        cls.count += 1
        return cls.count
    
    @classmethod
    def get_count(cls):
        return cls.count

# 使用计数器
print(f"Initial count: {Counter.get_count()}")
print(f"After increment: {Counter.increment()}")
print(f"After another increment: {Counter.increment()}")
print(f"Final count: {Counter.get_count()}")
