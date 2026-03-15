# Python面向对象编程

## 1. 类和对象的基本概念

### 代码示例

```python
# 01_class_basic.py

# 定义一个简单的类
class Person:
    """人这个类"""
    
    # 类变量
    species = "Homo sapiens"
    
    # 初始化方法
    def __init__(self, name, age):
        # 实例变量
        self.name = name
        self.age = age
    
    # 实例方法
    def greet(self):
        """打招呼"""
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")
    
    # 实例方法
    def celebrate_birthday(self):
        """庆祝生日"""
        self.age += 1
        print(f"Happy birthday! I am now {self.age} years old.")

# 创建对象
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

# 访问实例变量
print(f"{person1.name} is {person1.age} years old")
print(f"{person2.name} is {person2.age} years old")

# 调用实例方法
person1.greet()
person2.greet()

# 访问类变量
print(f"Person.species = {Person.species}")
print(f"person1.species = {person1.species}")

# 修改实例变量
person1.celebrate_birthday()
print(f"{person1.name} is now {person1.age} years old")
```

## 2. 继承

### 代码示例

```python
# 02_inheritance.py

# 父类
class Animal:
    """动物类"""
    
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        """发出声音"""
        print("Some generic sound")

# 子类
class Dog(Animal):
    """狗类"""
    
    def __init__(self, name, breed):
        # 调用父类的初始化方法
        super().__init__(name)
        self.breed = breed
    
    # 重写父类方法
    def speak(self):
        """发出狗叫声"""
        print("Woof! Woof!")

# 子类
class Cat(Animal):
    """猫类"""
    
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color
    
    def speak(self):
        """发出猫叫声"""
        print("Meow! Meow!")

# 创建对象
animal = Animal("Generic Animal")
dog = Dog("Fido", "Labrador")
cat = Cat("Whiskers", "Tabby")

# 调用方法
animal.speak()
dog.speak()
cat.speak()

# 访问属性
print(f"Dog: {dog.name}, Breed: {dog.breed}")
print(f"Cat: {cat.name}, Color: {cat.color}")

# 检查类型
print(f"Is dog an Animal? {isinstance(dog, Animal)}")
print(f"Is cat an Animal? {isinstance(cat, Animal)}")
print(f"Is animal a Dog? {isinstance(animal, Dog)}")
```

## 3. 多态

### 代码示例

```python
# 03_polymorphism.py

class Shape:
    """形状类"""
    def area(self):
        """计算面积"""
        pass

class Rectangle(Shape):
    """矩形类"""
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        """计算矩形面积"""
        return self.width * self.height

class Circle(Shape):
    """圆形类"""
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        """计算圆形面积"""
        import math
        return math.pi * self.radius ** 2

class Triangle(Shape):
    """三角形类"""
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def area(self):
        """计算三角形面积"""
        return 0.5 * self.base * self.height

# 多态函数
def print_area(shape):
    """打印形状的面积"""
    print(f"Area: {shape.area()}")

# 创建不同的形状对象
rectangle = Rectangle(5, 10)
circle = Circle(7)
triangle = Triangle(6, 8)

# 调用相同的函数，传入不同的对象
print_area(rectangle)  # 输出矩形面积
print_area(circle)     # 输出圆形面积
print_area(triangle)   # 输出三角形面积

# 列表中的多态
shapes = [rectangle, circle, triangle]
for shape in shapes:
    print(f"Area: {shape.area()}")
```

## 4. 封装

### 代码示例

```python
# 04_encapsulation.py

class BankAccount:
    """银行账户类"""
    
    def __init__(self, account_number, balance=0):
        # 公共属性
        self.account_number = account_number
        # 私有属性（以双下划线开头）
        self.__balance = balance
    
    # 公共方法
    def deposit(self, amount):
        """存款"""
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("Deposit amount must be positive")
    
    def withdraw(self, amount):
        """取款"""
        if amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                print(f"Withdrew ${amount}. New balance: ${self.__balance}")
            else:
                print("Insufficient funds")
        else:
            print("Withdrawal amount must be positive")
    
    # 公共方法，用于获取私有属性
    def get_balance(self):
        """获取余额"""
        return self.__balance

# 创建银行账户对象
account = BankAccount("123456789", 1000)

# 访问公共属性
print(f"Account number: {account.account_number}")

# 调用公共方法
account.deposit(500)
account.withdraw(200)

# 尝试直接访问私有属性（会失败）
# print(f"Balance: {account.__balance}")  # 这会引发错误

# 通过公共方法访问私有属性
print(f"Balance: ${account.get_balance()}")

# 注意：Python的私有属性只是名称修饰，仍然可以通过特殊方式访问
# print(f"Balance: {account._BankAccount__balance}")  # 不推荐这样做
```

## 5. 类方法和静态方法

### 代码示例

```python
# 05_class_static_methods.py

class Math:
    """数学工具类"""
    
    # 类变量
    pi = 3.14159
    
    # 类方法（使用@classmethod装饰器）
    @classmethod
    def circle_area(cls, radius):
        """计算圆形面积"""
        return cls.pi * radius ** 2
    
    # 静态方法（使用@staticmethod装饰器）
    @staticmethod
    def add(a, b):
        """加法运算"""
        return a + b
    
    @staticmethod
    def subtract(a, b):
        """减法运算"""
        return a - b

# 使用类方法
print(f"Circle area with radius 5: {Math.circle_area(5)}")

# 使用静态方法
print(f"5 + 3 = {Math.add(5, 3)}")
print(f"5 - 3 = {Math.subtract(5, 3)}")

# 类方法也可以通过实例调用
math_instance = Math()
print(f"Circle area with radius 3: {math_instance.circle_area(3)}")

# 静态方法也可以通过实例调用
print(f"10 + 20 = {math_instance.add(10, 20)}")
```

## 6. 特殊方法

### 代码示例

```python
# 06_special_methods.py

class Person:
    """人类"""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    # 字符串表示
    def __str__(self):
        """返回对象的字符串表示"""
        return f"Person(name='{self.name}', age={self.age})"
    
    # repr表示（更详细的表示）
    def __repr__(self):
        """返回对象的官方字符串表示"""
        return f"Person('{self.name}', {self.age})"
    
    # 加法运算
    def __add__(self, other):
        """两个Person对象的年龄之和"""
        if isinstance(other, Person):
            return self.age + other.age
        return NotImplemented
    
    # 比较运算
    def __eq__(self, other):
        """比较两个Person对象是否相等"""
        if isinstance(other, Person):
            return self.name == other.name and self.age == other.age
        return False
    
    # 长度（这里返回年龄）
    def __len__(self):
        """返回对象的长度"""
        return self.age

# 创建Person对象
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

# 使用__str__方法
print(person1)  # 调用str(person1)

# 使用__repr__方法
print(repr(person1))  # 调用repr(person1)

# 使用__add__方法
print(f"Total age: {person1 + person2}")

# 使用__eq__方法
person3 = Person("Alice", 25)
print(f"person1 == person3: {person1 == person3}")
print(f"person1 == person2: {person1 == person2}")

# 使用__len__方法
print(f"Length of person1: {len(person1)}")
```

## 7. 属性装饰器

### 代码示例

```python
# 07_property_decorator.py

class Person:
    """人类"""
    
    def __init__(self, name, age):
        self._name = name
        self._age = age
    
    # 属性装饰器（getter）
    @property
    def name(self):
        """获取姓名"""
        return self._name
    
    # setter方法
    @name.setter
    def name(self, value):
        """设置姓名"""
        if isinstance(value, str) and value.strip():
            self._name = value
        else:
            raise ValueError("Name must be a non-empty string")
    
    # 属性装饰器（getter）
    @property
    def age(self):
        """获取年龄"""
        return self._age
    
    # setter方法
    @age.setter
    def age(self, value):
        """设置年龄"""
        if isinstance(value, int) and value >= 0:
            self._age = value
        else:
            raise ValueError("Age must be a non-negative integer")

# 创建Person对象
person = Person("Alice", 25)

# 使用getter
print(f"Name: {person.name}")
print(f"Age: {person.age}")

# 使用setter
person.name = "Bob"
person.age = 30
print(f"Updated name: {person.name}")
print(f"Updated age: {person.age}")

# 尝试设置无效值
# person.name = ""  # 会引发ValueError
# person.age = -5   # 会引发ValueError
```

## 8. 抽象类

### 代码示例

```python
# 08_abstract_class.py

from abc import ABC, abstractmethod

class Shape(ABC):
    """形状抽象类"""
    
    @abstractmethod
    def area(self):
        """计算面积"""
        pass
    
    @abstractmethod
    def perimeter(self):
        """计算周长"""
        pass

class Rectangle(Shape):
    """矩形类"""
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        """计算矩形面积"""
        return self.width * self.height
    
    def perimeter(self):
        """计算矩形周长"""
        return 2 * (self.width + self.height)

class Circle(Shape):
    """圆形类"""
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        """计算圆形面积"""
        import math
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        """计算圆形周长"""
        import math
        return 2 * math.pi * self.radius

# 不能直接实例化抽象类
# shape = Shape()  # 会引发TypeError

# 实例化具体子类
rectangle = Rectangle(5, 10)
circle = Circle(7)

print(f"Rectangle area: {rectangle.area()}")
print(f"Rectangle perimeter: {rectangle.perimeter()}")
print(f"Circle area: {circle.area()}")
print(f"Circle perimeter: {circle.perimeter()}")
```

## 练习

1. 定义一个 `Car` 类，包含品牌、型号、年份等属性，以及启动、加速、刹车等方法
2. 定义一个 `Employee` 类，包含姓名、工号、工资等属性，以及计算工资、打印信息等方法
3. 定义一个 `Student` 类和 `Teacher` 类，都继承自 `Person` 类，添加各自特有的属性和方法
4. 定义一个 `Shape` 抽象类，以及 `Square`、`Triangle` 等子类，实现面积和周长的计算
5. 使用属性装饰器为 `Person` 类添加 `fullname` 属性，自动组合 `firstname` 和 `lastname`
