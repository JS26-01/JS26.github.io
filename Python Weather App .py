import requests

api_key= "b3490d891c2357e714ff50238f9028dc"

user_input = input("enter city: ")

weather_data = requests.get(
    f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&appid={api_key}")

weather= weather_data.json()['weather'][0]['main']
temp = weather_data.json()['main']['temp']
temp_max = weather_data.json()['main']['temp_max']
temp_min = weather_data.json()['main']['temp_min']
humidity = weather_data.json()['main']['humidity']

print(f"The weather is {weather} and the temperature is {round(temp)} f "
      f"and the humidity is {round(humidity)}% "
      f"and the high is {round(temp_max)} f and the low is {round(temp_min)} f")
