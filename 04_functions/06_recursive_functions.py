# 06_recursive_functions.py

# 计算阶乘
def factorial(n):
    """计算阶乘"""
    if n == 1:
        return 1
    else:
        return n * factorial(n-1)

# 调用递归函数
print("5! =", factorial(5))

# 斐波那契数列
def fibonacci(n):
    """计算斐波那契数列的第n项"""
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# 调用递归函数
print("斐波那契数列第10项:", fibonacci(10))
