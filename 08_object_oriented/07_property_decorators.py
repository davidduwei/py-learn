# 属性装饰器

class Person:
    """人员类"""
    
    def __init__(self, name, age):
        self.name = name
        self._age = age  # 受保护的属性
    
    # 使用@property装饰器创建只读属性
    @property
    def age(self):
        """年龄属性"""
        return self._age
    
    # 使用@age.setter创建setter方法
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value
    
    # 使用@age.deleter创建deleter方法
    @age.deleter
    def age(self):
        del self._age

# 创建对象
person = Person("Alice", 30)

# 访问属性
print(f"Name: {person.name}")
print(f"Age: {person.age}")

# 修改属性
person.age = 31
print(f"Updated age: {person.age}")

# 尝试设置无效值
try:
    person.age = -5
except ValueError as e:
    print(f"Error: {e}")

# 删除属性
del person.age

# 尝试访问已删除的属性
try:
    print(f"Age after deletion: {person.age}")
except AttributeError as e:
    print(f"Error: {e}")

# 另一个示例：计算属性
class Rectangle:
    """矩形类"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    @property
    def area(self):
        """面积属性"""
        return self.width * self.height
    
    @property
    def perimeter(self):
        """周长属性"""
        return 2 * (self.width + self.height)

# 创建矩形
rect = Rectangle(5, 3)
print(f"Width: {rect.width}")
print(f"Height: {rect.height}")
print(f"Area: {rect.area}")
print(f"Perimeter: {rect.perimeter}")

# 修改尺寸
rect.width = 10
rect.height = 6
print(f"Updated area: {rect.area}")
print(f"Updated perimeter: {rect.perimeter}")
