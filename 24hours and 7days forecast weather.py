import requests
import json

api_endpoint = "http://api.openweathermap.org/data/2.5/forecast"
api_key = "f6d05112e4738f2ca67fbf2fd6584c7a"

cities = ["London,UK", "Paris,FR", "Berlin,DE", "Rome,IT", "New York,US"]

weather_data = {}

for city in cities:
    
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    # Send API request and get response
    response = requests.get(api_endpoint, params=params)

    # Parse JSON response
    data = json.loads(response.text)

    # Extract weather data for 24 hours and next 7 days
    weather_data[city] = data["list"]

# Print weather data for each city
for city, data in weather_data.items():
    print(f"Weather forecast for {city}:")
    for weather in data:
        print(f"Date: {weather['dt_txt']}")
        print(f"Temperature: {weather['main']['temp']}°C")
        print(f"Humidity: {weather['main']['humidity']}%")
        print(f"Wind Speed: {weather['wind']['speed']} m/s")
        print("------------")