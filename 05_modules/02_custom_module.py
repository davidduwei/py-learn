# 02_custom_module.py

# 导入自定义模块
import my_module

# 使用模块中的变量
print("PI的值:", my_module.PI)

# 使用模块中的函数
print(my_module.greet("Alice"))
print("圆的面积:", my_module.calculate_area(5))
print("圆的周长:", my_module.calculate_circumference(5))

# 导入模块中的特定函数
from my_module import greet, calculate_area

print(greet("Bob"))
print("圆的面积:", calculate_area(10))
