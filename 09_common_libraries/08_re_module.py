# re模块的使用

import re

# 基本匹配
print("=== 基本匹配 ===")
text = "The quick brown fox jumps over the lazy dog"

# 搜索匹配
match = re.search(r"fox", text)
if match:
    print(f"Found 'fox' at position: {match.start()}-{match.end()}")
    print(f"Matched text: {match.group()}")

# 匹配多个结果
print("\n=== 匹配多个结果 ===")
pattern = r"the"
matches = re.findall(pattern, text, re.IGNORECASE)  # 忽略大小写
print(f"Found '{pattern}' {len(matches)} times: {matches}")

# 正则表达式元字符
print("\n=== 正则表达式元字符 ===")

# 匹配数字
text2 = "Contact us at 123-456-7890 or 987-654-3210"
phone_pattern = r"\d{3}-\d{3}-\d{4}"
phone_numbers = re.findall(phone_pattern, text2)
print(f"Phone numbers found: {phone_numbers}")

# 匹配邮箱
text3 = "Emails: user@example.com, admin@test.org, invalid-email"
email_pattern = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"
email_addresses = re.findall(email_pattern, text3)
print(f"Email addresses found: {email_addresses}")

# 分组匹配
print("\n=== 分组匹配 ===")
text4 = "Date: 2023-12-25"
date_pattern = r"(\d{4})-(\d{2})-(\d{2})"
match = re.search(date_pattern, text4)
if match:
    print(f"Full match: {match.group()}")
    print(f"Year: {match.group(1)}")
    print(f"Month: {match.group(2)}")
    print(f"Day: {match.group(3)}")

# 替换
print("\n=== 替换 ===")
text5 = "Hello World, hello Python"
# 替换所有hello为Hi（忽略大小写）
replaced = re.sub(r"hello", "Hi", text5, flags=re.IGNORECASE)
print(f"Original: {text5}")
print(f"Replaced: {replaced}")

# 分割
print("\n=== 分割 ===")
text6 = "apple, banana; cherry|date"
# 根据多种分隔符分割
parts = re.split(r"[,;|]", text6)
print(f"Original: {text6}")
print(f"Split parts: {[part.strip() for part in parts]}")

# 贪婪匹配与非贪婪匹配
print("\n=== 贪婪匹配与非贪婪匹配 ===")
text7 = "<div>Content 1</div><div>Content 2</div>"

# 贪婪匹配（默认）
greedy_pattern = r"<div>.*</div>"
greedy_match = re.search(greedy_pattern, text7)
if greedy_match:
    print(f"Greedy match: {greedy_match.group()}")

# 非贪婪匹配
non_greedy_pattern = r"<div>.*?</div>"
non_greedy_matches = re.findall(non_greedy_pattern, text7)
print(f"Non-greedy matches: {non_greedy_matches}")

# 编译正则表达式
print("\n=== 编译正则表达式 ===")
# 编译正则表达式以提高性能
compiled_pattern = re.compile(r"\d+")
text8 = "There are 123 apples and 456 oranges"
numbers = compiled_pattern.findall(text8)
print(f"Numbers found: {numbers}")
