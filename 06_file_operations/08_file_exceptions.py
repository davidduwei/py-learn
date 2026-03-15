# 08_file_exceptions.py

try:
    with open("non_existent_file.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("错误: 文件不存在")
except PermissionError:
    print("错误: 没有权限访问文件")
except Exception as e:
    print(f"错误: {e}")
finally:
    print("无论是否发生异常，都会执行这里")

# 处理多个文件
files = ["file1.txt", "file2.txt", "file3.txt"]

for file_name in files:
    try:
        with open(file_name, "r") as file:
            content = file.read()
            print(f"{file_name} 内容: {content}")
    except FileNotFoundError:
        print(f"{file_name} 不存在")
