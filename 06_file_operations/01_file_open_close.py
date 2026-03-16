# 01_file_open_close.py
# 打开文件（默认模式为'r'，只读）
import os


try:
    file = open("example.txt", "r")
    file.close()
except Exception as e:
    print(f"Error: {e}")

# 关闭文件

# 使用with语句（推荐）
if not os.path.exists("example.txt"):
    with open("example.txt", "r") as file:
        file.write('Hello World!')
        print("File created successfully.")
    # 在这里操作文件
# 文件会自动关闭

# 打开模式
# 'r' - 只读（默认）
# 'w' - 写入（会覆盖已有内容）
# 'a' - 追加（在文件末尾添加内容）
# 'x' - 独占创建（如果文件已存在则失败）
# 'b' - 二进制模式
# 't' - 文本模式（默认）
# '+' - 读写模式

# 示例：写入模式
with open("example.txt", "w") as file:
    file.write("Hello, World!")

# 示例：追加模式
with open("example.txt", "a") as file:
    file.write("\nWelcome to Python!")
