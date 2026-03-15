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
