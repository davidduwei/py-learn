# my_package/module3.py

# 相对导入同一包中的模块
from . import module1
from .module2 import calculate

print(module1.greet("David"))
print(calculate(20, 5, "add"))

# 相对导入父包
# from .. import some_module  # 从父包导入
