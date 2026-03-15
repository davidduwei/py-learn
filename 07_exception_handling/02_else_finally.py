# 02_else_finally.py

# else子句 - 当try块没有异常时执行
try:
    result = 10 / 2
except ZeroDivisionError:
    print("错误: 除以零")
else:
    print(f"计算结果: {result}")

# finally子句 - 无论是否有异常都会执行
try:
    file = open("example.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("错误: 文件不存在")
finally:
    # 确保文件被关闭
    if 'file' in locals():
        file.close()
    print("无论是否有异常，都会执行这里")

# 使用with语句（自动关闭文件）
try:
    with open("example.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("错误: 文件不存在")
finally:
    print("无论是否有异常，都会执行这里")
