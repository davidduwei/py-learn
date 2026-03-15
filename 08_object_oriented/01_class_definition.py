# 类的定义

class Person:
    """人员类"""
    
    # 类属性
    species = "Homo sapiens"
    
    # 初始化方法
    def __init__(self, name, age):
        # 实例属性
        self.name = name
        self.age = age
    
    # 实例方法
    def greet(self):
        return f"Hello, my name is {self.name}."
    
    def celebrate_birthday(self):
        self.age += 1
        return f"Happy birthday! Now I'm {self.age} years old."

# 创建对象
person1 = Person("Alice", 30)
person2 = Person("Bob", 25)

# 访问属性
print(f"Person species: {Person.species}")
print(f"{person1.name} is {person1.age} years old")
print(f"{person2.name} is {person2.age} years old")

# 调用方法
print(person1.greet())
print(person1.celebrate_birthday())
print(person2.greet())
