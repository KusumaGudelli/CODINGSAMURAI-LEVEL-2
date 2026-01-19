import tkinter as tk
import requests

API_KEY = "66ca155866ac69c37b147c51255867a9"

def get_weather():
    city = city_entry.get().strip()
    url =f"https://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={API_KEY}&units=metric"

    
    try:
        response = requests.get(url)
        data = response.json()

        if str(data["cod"]) == "200":
            temp = data["main"]["temp"]
            weather = data["weather"][0]["description"]
            result_label.config(text=f"Temperature: {temp}°C\nWeather: {weather}")
        else:
            result_label.config(text="City not found")

    except:
        result_label.config(text="Error fetching data")

root = tk.Tk()
root.title("Weather App")
root.geometry("300x300")
root.resizable(False, False)

tk.Label(root, text="Enter City", font=("Arial", 12)).pack(pady=10)
city_entry = tk.Entry(root, font=("Arial", 12))
city_entry.pack(pady=5)

tk.Button(root, text="Get Weather", command=get_weather).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=20)

root.mainloop()
