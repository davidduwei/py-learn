#!/usr/bin/env python3
# 天气查询应用

import requests
import json
import os
from datetime import datetime

# 请替换为你的OpenWeatherMap API密钥
API_KEY = "YOUR_API_KEY"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
HISTORY_FILE = "weather_history.json"

def load_history():
    """加载查询历史"""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_history(history):
    """保存查询历史"""
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=2)

def get_weather(city):
    """获取天气信息"""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",  # 使用摄氏度
        "lang": "zh_cn"  # 使用中文
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()  # 检查是否有HTTP错误
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None

def display_weather(weather_data):
    """显示天气信息"""
    if not weather_data:
        print("Failed to get weather data!")
        return
    
    try:
        city = weather_data["name"]
        country = weather_data["sys"]["country"]
        condition = weather_data["weather"][0]["description"]
        temperature = weather_data["main"]["temp"]
        humidity = weather_data["main"]["humidity"]
        wind_speed = weather_data["wind"]["speed"]
        pressure = weather_data["main"]["pressure"]
        
        print(f"\nWeather in {city}, {country}:")
        print(f"- Condition: {condition}")
        print(f"- Temperature: {temperature}°C")
        print(f"- Humidity: {humidity}%")
        print(f"- Wind speed: {wind_speed} m/s")
        print(f"- Pressure: {pressure} hPa")
        
        # 保存到历史记录
        history = load_history()
        history.append({
            "city": f"{city}, {country}",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        # 只保留最近10条记录
        if len(history) > 10:
            history = history[-10:]
        save_history(history)
        
    except KeyError as e:
        print(f"Error parsing weather data: {e}")

def view_history():
    """查看查询历史"""
    history = load_history()
    if not history:
        print("No search history found!")
        return
    
    print("\nSearch history:")
    for i, item in enumerate(history, 1):
        print(f"{i}. {item['city']} ({item['timestamp']})")

def main():
    """主函数"""
    if API_KEY == "YOUR_API_KEY":
        print("Please replace YOUR_API_KEY with your actual OpenWeatherMap API key!")
        print("You can get an API key from https://openweathermap.org/")
        return
    
    while True:
        print("\nWeather App")
        print("1. Check weather by city")
        print("2. View search history")
        print("3. Exit")
        
        choice = input("\nEnter your choice: ").strip()
        
        if choice == '1':
            city = input("Enter city name: ").strip()
            if city:
                weather_data = get_weather(city)
                display_weather(weather_data)
            else:
                print("City name cannot be empty!")
        elif choice == '2':
            view_history()
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
