# 01_function_definition.py

# 定义函数
def greet():
    """打印问候语"""
    print("Hello, World!")

# 调用函数
greet()

# 带参数的函数
def greet_name(name):
    """向指定的人打招呼"""
    print(f"Hello, {name}!")

# 调用带参数的函数
greet_name("Alice")

# 带返回值的函数
def add(a, b):
    """计算两个数的和"""
    return a + b

# 调用带返回值的函数
result = add(3, 5)
print("3 + 5 =", result)
