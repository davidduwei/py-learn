# 多态

class Animal:
    """动物基类"""
    
    def speak(self):
        raise NotImplementedError("Subclass must implement abstract method")

class Dog(Animal):
    """狗子类"""
    
    def speak(self):
        return "Woof!"

class Cat(Animal):
    """猫子类"""
    
    def speak(self):
        return "Meow!"

class Cow(Animal):
    """牛子类"""
    
    def speak(self):
        return "Moo!"

# 多态函数
def animal_sound(animal):
    """接受任何Animal子类的对象并调用其speak方法"""
    return animal.speak()

# 创建对象
dog = Dog()
cat = Cat()
cow = Cow()

# 演示多态
print(f"Dog says: {animal_sound(dog)}")
print(f"Cat says: {animal_sound(cat)}")
print(f"Cow says: {animal_sound(cow)}")

# 多态列表
animals = [dog, cat, cow]
for animal in animals:
    print(f"{type(animal).__name__} says: {animal.speak()}")
