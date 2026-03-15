# 09_closures.py

def outer_function(x):
    """外部函数"""
    def inner_function(y):
        """内部函数"""
        return x + y
    return inner_function

# 创建闭包
add_five = outer_function(5)
add_ten = outer_function(10)

# 调用闭包
print(add_five(3))  # 5 + 3 = 8
print(add_ten(3))   # 10 + 3 = 13
