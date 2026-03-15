# 05_file_directory_operations.py

import os

# 获取当前目录
print("当前目录:", os.getcwd())

# 列出目录内容
print("目录内容:", os.listdir("."))

# 创建目录
os.makedirs("new_directory", exist_ok=True)
print("创建目录后:", os.listdir("."))

# 重命名文件或目录
if os.path.exists("example.txt"):
    os.rename("example.txt", "renamed_example.txt")
    print("重命名后:", os.listdir("."))

# 删除文件
if os.path.exists("binary.bin"):
    os.remove("binary.bin")
    print("删除文件后:", os.listdir("."))

# 删除目录
if os.path.exists("new_directory"):
    os.rmdir("new_directory")
    print("删除目录后:", os.listdir("."))

# 检查文件或目录是否存在
print("example.txt exists:", os.path.exists("example.txt"))
print("renamed_example.txt exists:", os.path.exists("renamed_example.txt"))

# 检查是否是文件
print("renamed_example.txt is file:", os.path.isfile("renamed_example.txt"))

# 检查是否是目录
print(". is directory:", os.path.isdir("."))

# 获取文件大小
if os.path.exists("renamed_example.txt"):
    print("文件大小:", os.path.getsize("renamed_example.txt"), "bytes")
