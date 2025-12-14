from weather_classes import WeatherAPI

def fetch_weather(city):
    api_key = "28c7f19b21584080b01113039251609"
    weather = WeatherAPI(api_key)
    data = weather.get_weather(city)
    return data, city

