# 08_function_scope.py

# 全局变量
x = 10

def test_global():
    """访问全局变量"""
    print(f"全局变量x: {x}")

def test_local():
    """定义局部变量"""
    x = 20  # 局部变量，不会修改全局变量
    print(f"局部变量x: {x}")

def test_global_modify():
    """修改全局变量"""
    global x
    x = 30
    print(f"修改后的全局变量x: {x}")

# 调用函数
test_global()
test_local()
print(f"调用test_local后，全局变量x: {x}")
test_global_modify()
print(f"调用test_global_modify后，全局变量x: {x}")
