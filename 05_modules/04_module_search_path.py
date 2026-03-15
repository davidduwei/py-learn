# 04_module_search_path.py

import sys

# 查看模块搜索路径
print("模块搜索路径:")
for path in sys.path:
    print(path)

# 添加自定义搜索路径
sys.path.append("/path/to/your/modules")
print("\n添加后的搜索路径:")
print(sys.path[-1])
