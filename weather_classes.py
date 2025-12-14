import requests

class WeatherAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.weatherapi.com/v1"
    
    def get_weather(self, city):
        url = f"{self.base_url}/current.json?key={self.api_key}&q={city}"
        response = requests.get(url)
        return response.json()
    

