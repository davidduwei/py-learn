# 天气查询应用

一个简单的命令行天气查询应用，使用OpenWeatherMap API获取天气信息。

## 功能

- 根据城市名称查询天气
- 显示当前天气状况
- 显示温度、湿度、风速等详细信息
- 保存查询历史

## 运行方式

1. 首先，你需要在OpenWeatherMap网站注册并获取API密钥
2. 将API密钥添加到`weather.py`文件中的`API_KEY`变量
3. 安装所需依赖：`pip install requests`
4. 运行应用：`python weather.py`

## 使用示例

```
Weather App
1. Check weather by city
2. View search history
3. Exit

Enter your choice: 1
Enter city name: New York

Weather in New York, US:
- Condition: Clear sky
- Temperature: 22.5°C
- Humidity: 65%
- Wind speed: 5.2 m/s
- Pressure: 1013 hPa

Enter your choice: 2
Search history:
1. New York, US (2023-12-25 12:00:00)

Enter your choice: 3
Exiting...
```

## 注意事项

- 本应用使用OpenWeatherMap的免费API，有一定的调用限制
- 需要确保你的网络连接正常
- API密钥应该妥善保管，不要分享给他人
