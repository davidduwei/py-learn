# 01_basic_exception.py

# 基本的try-except

try:
    # 可能会引发异常的代码
    result = 10 / 0
except ZeroDivisionError:
    # 处理特定的异常
    print("错误: 除以零")

# 捕获多个异常
try:
    # 可能会引发异常的代码
    num = int(input("请输入一个数字: "))
    result = 10 / num
except ZeroDivisionError:
    print("错误: 除以零")
except ValueError:
    print("错误: 输入不是有效的数字")

# 捕获所有异常
try:
    # 可能会引发异常的代码
    result = 10 / 0
except Exception as e:
    # 捕获所有异常
    print(f"错误: {e}")
