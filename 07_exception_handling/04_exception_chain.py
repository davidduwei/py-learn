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
