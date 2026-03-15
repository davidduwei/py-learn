# os模块的使用

import os

# 获取当前工作目录
print(f"Current working directory: {os.getcwd()}")

# 列出目录内容
print("\nDirectory contents:")
for item in os.listdir('.'):
    print(f"  - {item}")

# 创建新目录
try:
    os.mkdir('test_dir')
    print("\nCreated test_dir directory")
except FileExistsError:
    print("\ntest_dir directory already exists")

# 检查路径是否存在
print(f"\nDoes test_dir exist? {os.path.exists('test_dir')}")
print(f"Is test_dir a directory? {os.path.isdir('test_dir')}")
print(f"Is this file a file? {os.path.isfile(__file__)}")

# 获取文件路径信息
print(f"\nAbsolute path of this file: {os.path.abspath(__file__)}")
print(f"Directory name: {os.path.dirname(__file__)}")
print(f"Base name: {os.path.basename(__file__)}")

# 路径拼接
path1 = "dir1"
path2 = "file.txt"
full_path = os.path.join(path1, path2)
print(f"\nJoined path: {full_path}")

# 环境变量
print("\nEnvironment variables:")
print(f"HOME: {os.environ.get('HOME', 'Not set')}")
print(f"PATH: {os.environ.get('PATH', 'Not set')[:100]}...")  # 只显示前100个字符

# 执行系统命令
print("\nExecuting system command:")
os.system('echo Hello from os.system')

# 使用subprocess模块执行命令（更推荐）
import subprocess
print("\nExecuting command with subprocess:")
result = subprocess.run(['echo', 'Hello from subprocess'], capture_output=True, text=True)
print(f"Output: {result.stdout.strip()}")

# 删除目录
try:
    os.rmdir('test_dir')
    print("\nRemoved test_dir directory")
except OSError:
    print("\nCould not remove test_dir directory")
