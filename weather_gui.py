import tkinter as tk
from weather_api import fetch_weather

cities = ["London", "Paris", "Berlin", "Madrid", "Rome", "Amsterdam", "Vienna", "Prague", "Warsaw", "Budapest"]

def show_weather():
    selected_city = city_var.get()
    try:
        data, city = fetch_weather(selected_city)
        location = data["location"]["name"]
        time = data["location"]["localtime"]
        temp = data["current"]["temp_c"]
        feels_like = data["current"]["feelslike_c"]
        desc = data["current"]["condition"]["text"]
        humidity = data["current"]["humidity"]
        wind = data["current"]["wind_kph"]
        pressure = data["current"]["pressure_mb"]
        
        result_text = f"City: {location}\n"
        result_text += f"Time: {time}\n"
        result_text += f"Temperature: {temp}°C\n"
        result_text += f"Feels like: {feels_like}°C\n"
        result_text += f"Condition: {desc}\n"
        result_text += f"Humidity: {humidity}%\n"
        result_text += f"Wind: {wind} km/h\n"
        result_text += f"Pressure: {pressure} mb"
        
        label.config(text=result_text)
    except Exception as e:
        label.config(text=f"Error: {str(e)}")

root = tk.Tk()
root.title("Weather App")
root.geometry("400x400")

city_label = tk.Label(root, text="Select City:", font=("Arial", 10))
city_label.pack(pady=10)

city_var = tk.StringVar(root)
city_var.set(cities[0])
dropdown = tk.OptionMenu(root, city_var, *cities)
dropdown.pack(pady=5)

label = tk.Label(root, text="Click button to get weather", font=("Arial", 12))
label.pack(pady=20)

button = tk.Button(root, text="Get Weather", command=show_weather)
button.pack()

root.mainloop()

