# datetime模块的使用

from datetime import datetime, date, time, timedelta

# 获取当前日期和时间
now = datetime.now()
print(f"Current datetime: {now}")
print(f"Current date: {now.date()}")
print(f"Current time: {now.time()}")

# 创建特定的日期和时间
specific_date = date(2023, 12, 25)
specific_time = time(12, 30, 45)
specific_datetime = datetime(2023, 12, 25, 12, 30, 45)

print(f"\nSpecific date: {specific_date}")
print(f"Specific time: {specific_time}")
print(f"Specific datetime: {specific_datetime}")

# 日期时间组件
print(f"\nYear: {now.year}")
print(f"Month: {now.month}")
print(f"Day: {now.day}")
print(f"Hour: {now.hour}")
print(f"Minute: {now.minute}")
print(f"Second: {now.second}")
print(f"Microsecond: {now.microsecond}")
print(f"Weekday: {now.weekday()} (0=Monday, 6=Sunday)")

# 格式化日期时间
formatted1 = now.strftime("%Y-%m-%d %H:%M:%S")
formatted2 = now.strftime("%A, %B %d, %Y")
formatted3 = now.strftime("%I:%M %p")

print(f"\nFormatted 1: {formatted1}")
print(f"Formatted 2: {formatted2}")
print(f"Formatted 3: {formatted3}")

# 解析字符串为日期时间
parse_string = "2023-12-25 12:30:45"
parsed = datetime.strptime(parse_string, "%Y-%m-%d %H:%M:%S")
print(f"\nParsed datetime: {parsed}")

# 时间差计算
today = date.today()
tomorrow = today + timedelta(days=1)
yesterday = today - timedelta(days=1)
next_week = today + timedelta(weeks=1)

print(f"\nToday: {today}")
print(f"Tomorrow: {tomorrow}")
print(f"Yesterday: {yesterday}")
print(f"Next week: {next_week}")

# 时间差
start = datetime.now()
# 模拟一些操作
import time
time.sleep(0.5)
end = datetime.now()
duration = end - start

print(f"\nDuration: {duration}")
print(f"Duration in seconds: {duration.total_seconds()}")
print(f"Duration days: {duration.days}")
print(f"Duration seconds: {duration.seconds}")
