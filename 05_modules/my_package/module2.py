# my_package/module2.py

def calculate(a, b, operation="add"):
    """执行基本计算"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b != 0:
            return a / b
        else:
            return "除数不能为零"
    else:
        return "不支持的操作"
