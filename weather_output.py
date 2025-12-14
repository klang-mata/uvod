from weather_classes import WeatherAPI
import json

api_key = "28c7f19b21584080b01113039251609"
weather = WeatherAPI(api_key)

city = "Prague"
data = weather.get_weather(city)

print(json.dumps(data, indent=2))

