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
