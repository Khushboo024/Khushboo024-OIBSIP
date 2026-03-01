import requests
import tkinter as tk
from tkinter import messagebox

def get_weather():
    city = city_entry.get()

    if city == "":
        messagebox.showerror("Error", "Please enter city name")
        return

    api_key = "79ce13d0756d7006f5b19081afe3f9dd"

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]

        result_label.config(
            text=f"Weather of {city}\nTemp: {temp} °C\nHumidity: {humidity}%\nCondition: {condition}"
        )
    else:
        messagebox.showerror("Error", "City not found")


root = tk.Tk()
root.title("Simple Weather App")
root.geometry("400x350")

title_label = tk.Label(root, text="Weather App", font=("Arial", 16))
title_label.pack(pady=10)

city_entry = tk.Entry(root, width=25)
city_entry.pack(pady=5)

search_button = tk.Button(root, text="Get Weather", command=get_weather)
search_button.pack(pady=10)

result_label = tk.Label(root, text="", justify="center")
result_label.pack(pady=10)

root.mainloop()
