# 03_package_usage.py

# 导入整个包
import my_package

# 使用包级变量
print("包名:", my_package.PACKAGE_NAME)

# 使用包中的函数
print(my_package.greet("Alice"))
print(my_package.calculate(10, 5, "add"))
print(my_package.calculate(10, 5, "multiply"))

# 导入包中的特定模块
from my_package import module1, module2

print(module1.greet("Bob"))
print(module2.calculate(10, 5, "subtract"))

# 直接导入包中的函数
from my_package import greet, calculate

print(greet("Charlie"))
print(calculate(10, 5, "divide"))
