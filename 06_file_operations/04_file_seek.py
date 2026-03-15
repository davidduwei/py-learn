# 04_file_seek.py

with open("example.txt", "r") as file:
    # 获取当前位置
    print("初始位置:", file.tell())
    
    # 读取一些内容
    content = file.read(5)
    print("读取的内容:", content)
    print("当前位置:", file.tell())
    
    # 移动到文件开头
    file.seek(0)
    print("移动到开头后位置:", file.tell())
    
    # 移动到指定位置
    file.seek(10)
    print("移动到位置10后:", file.tell())
    
    # 读取剩余内容
    content = file.read()
    print("剩余内容:", content)
