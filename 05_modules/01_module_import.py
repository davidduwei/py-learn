# 01_module_import.py

# 导入整个模块
import math

# 使用模块中的函数
print("π的值:", math.pi)
print("平方根:", math.sqrt(16))
print("正弦值:", math.sin(math.pi/2))

# 导入模块中的特定函数
from math import pi, sqrt

print("π的值:", pi)
print("平方根:", sqrt(25))

# 导入模块中的所有函数
from math import *

print("余弦值:", cos(0))
print("正切值:", tan(math.pi/4))

# 使用别名
import math as m

print("π的值:", m.pi)
print("平方根:", m.sqrt(36))
