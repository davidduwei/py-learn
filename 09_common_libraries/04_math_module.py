# math模块的使用

import math

# 常量
print(f"Pi: {math.pi}")
print(f"Euler's number: {math.e}")
print(f"Tau: {math.tau}")
print(f"Infinity: {math.inf}")
print(f"Not a number: {math.nan}")

# 基本运算
print(f"\nSquare root of 16: {math.sqrt(16)}")
print(f"Cube root of 8: {math.cbrt(8)}")
print(f"2 to the power of 3: {math.pow(2, 3)}")
print(f"Natural logarithm of e: {math.log(math.e)}")
print(f"Log base 10 of 100: {math.log10(100)}")
print(f"Log base 2 of 8: {math.log2(8)}")

# 三角函数（弧度）
angle = math.pi / 4  # 45度
print(f"\nSine of {angle:.2f} radians: {math.sin(angle):.4f}")
print(f"Cosine of {angle:.2f} radians: {math.cos(angle):.4f}")
print(f"Tangent of {angle:.2f} radians: {math.tan(angle):.4f}")

# 反三角函数
print(f"\nArcsine of 0.5: {math.asin(0.5):.4f} radians")
print(f"Arccosine of 0.5: {math.acos(0.5):.4f} radians")
print(f"Arctangent of 1: {math.atan(1):.4f} radians")

# 角度转换
degrees = 45
radians = math.radians(degrees)
print(f"\n{degrees} degrees in radians: {radians:.4f}")
print(f"{radians:.4f} radians in degrees: {math.degrees(radians):.4f}")

# 取整函数
number = 3.7
print(f"\nOriginal number: {number}")
print(f"Floor: {math.floor(number)}")
print(f"Ceiling: {math.ceil(number)}")
print(f"Truncated: {math.trunc(number)}")

# 其他函数
print(f"\nAbsolute value of -5: {math.fabs(-5)}")
print(f"Factorial of 5: {math.factorial(5)}")
print(f"Greatest common divisor of 12 and 18: {math.gcd(12, 18)}")
print(f"Least common multiple of 4 and 6: {math.lcm(4, 6)}")
print(f"Modulus of 10 and 3: {math.fmod(10, 3)}")
print(f"Hypotenuse of 3 and 4: {math.hypot(3, 4)}")

# 双曲函数
print(f"\nHyperbolic sine of 1: {math.sinh(1):.4f}")
print(f"Hyperbolic cosine of 1: {math.cosh(1):.4f}")
print(f"Hyperbolic tangent of 1: {math.tanh(1):.4f}")
