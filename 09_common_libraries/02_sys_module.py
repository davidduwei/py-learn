# sys模块的使用

import sys

# 获取Python版本
print(f"Python version: {sys.version}")
print(f"Python version info: {sys.version_info}")

# 获取命令行参数
print(f"\nCommand line arguments: {sys.argv}")
print(f"Number of arguments: {len(sys.argv)}")
print(f"Script name: {sys.argv[0]}")

# 获取系统路径
print("\nSystem path:")
for path in sys.path[:5]:  # 只显示前5个路径
    print(f"  - {path}")

# 获取平台信息
print(f"\nPlatform: {sys.platform}")
print(f"Executable: {sys.executable}")

# 获取最大整数大小
print(f"\nMax integer size: {sys.maxsize}")

# 获取递归深度限制
print(f"Recursion depth limit: {sys.getrecursionlimit()}")

# 设置递归深度限制
try:
    sys.setrecursionlimit(1000)
    print(f"New recursion depth limit: {sys.getrecursionlimit()}")
except Exception as e:
    print(f"Error setting recursion limit: {e}")

# 标准输入输出
print("\nStandard streams:")
print(f"stdin: {sys.stdin}")
print(f"stdout: {sys.stdout}")
print(f"stderr: {sys.stderr}")

# 退出程序的函数
def exit_example():
    print("\nExiting with code 0")
    # sys.exit(0)  # 取消注释以测试退出功能

# 调用退出示例函数
exit_example()

# 模块导入相关
print("\nModule import example:")
print(f"sys module file: {sys.modules['sys'].__file__}")
