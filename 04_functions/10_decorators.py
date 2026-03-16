# 10_decorators.py

# 定义装饰器
def timing_decorator(func):
    """计时装饰器"""
    import time
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"函数 {func.__name__} 执行时间: {end_time - start_time:.4f} 秒")
        return result
    return wrapper

# 使用装饰器
@timing_decorator
def slow_function(n):
    """一个耗时的函数"""
    total = 0
    for i in range(n):
        total += i
    return total

# slow_function = timing_decorator(slow_function)
# 调用被装饰的函数
result = slow_function(1000000)
print("结果:", result)
