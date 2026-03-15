# Python异常处理

## 1. 异常的基本概念

异常是程序执行过程中发生的错误，比如除以零、文件不存在等。Python使用异常处理机制来捕获和处理这些错误，使程序能够优雅地处理错误而不是崩溃。

## 2. try-except语句

### 代码示例

```python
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
```

## 3. else和finally语句

### 代码示例

```python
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
```

## 4. 自定义异常

### 代码示例

```python
# 03_custom_exception.py

# 定义自定义异常
class CustomError(Exception):
    """自定义异常类"""
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

# 抛出自定义异常
def check_age(age):
    if age < 0:
        raise CustomError("年龄不能为负数")
    elif age > 150:
        raise CustomError("年龄不能超过150")
    else:
        print(f"年龄: {age}")

# 捕获自定义异常
try:
    check_age(-5)
except CustomError as e:
    print(f"错误: {e}")

try:
    check_age(200)
except CustomError as e:
    print(f"错误: {e}")

try:
    check_age(25)
except CustomError as e:
    print(f"错误: {e}")
```

## 5. 异常链

### 代码示例

```python
# 04_exception_chain.py

try:
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        # 重新抛出异常，并保留原始异常信息
        raise ValueError("计算错误") from e
except ValueError as e:
    print(f"捕获到异常: {e}")
    print(f"原始异常: {e.__cause__}")

# 隐式异常链
try:
    try:
        result = 10 / 0
    except ZeroDivisionError:
        # 重新抛出异常，隐式保留原始异常信息
        raise ValueError("计算错误")
except ValueError as e:
    print(f"捕获到异常: {e}")
    print(f"原始异常: {e.__context__}")
```

## 6. 异常处理最佳实践

### 代码示例

```python
# 05_best_practices.py

# 1. 只捕获特定的异常
try:
    result = 10 / 0
except ZeroDivisionError:
    print("错误: 除以零")

# 2. 使用finally清理资源
try:
    file = open("example.txt", "r")
    # 处理文件
finally:
    if 'file' in locals():
        file.close()

# 3. 使用with语句自动管理资源
with open("example.txt", "r") as file:
    # 处理文件
# 文件会自动关闭

# 4. 合理使用自定义异常
class InvalidInputError(Exception):
    pass

def process_input(value):
    if not value:
        raise InvalidInputError("输入不能为空")
    return value

try:
    result = process_input("")
except InvalidInputError as e:
    print(f"错误: {e}")

# 5. 避免过度使用异常
def divide(a, b):
    if b == 0:
        return None, "错误: 除以零"
    return a / b, None

result, error = divide(10, 0)
if error:
    print(error)
else:
    print(f"结果: {result}")
```

## 7. 常见异常类型

- **BaseException**: 所有异常的基类
- **Exception**: 所有非系统退出异常的基类
- **SyntaxError**: 语法错误
- **TypeError**: 类型错误
- **ValueError**: 值错误
- **ZeroDivisionError**: 除以零错误
- **FileNotFoundError**: 文件不存在错误
- **PermissionError**: 权限错误
- **ImportError**: 导入错误
- **IndexError**: 索引错误
- **KeyError**: 键错误
- **NameError**: 名称错误
- **AttributeError**: 属性错误

## 练习

1. 编写一个程序，捕获用户输入时的ValueError异常
2. 编写一个程序，使用try-finally确保文件被正确关闭
3. 定义一个自定义异常类，并在特定条件下抛出它
4. 编写一个程序，处理多个可能的异常类型
5. 编写一个函数，使用异常处理来验证用户输入
