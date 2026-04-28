import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")

def get_weather(city: str) -> str:
    """Get the current weather for a given city."""

    url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

    response = requests.get(url)

    if response.status_code != 200:
        return f"Could not fetch weather for {city}"

    data = response.json()

    city_name = data["location"]["name"]
    temp = data["current"]["temp_c"]
    condition = data["current"]["condition"]["text"]

    return f"The weather in {city_name} is {temp}°C with {condition}."




    '''try:
        url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

        response = requests.get(url, timeout=10)
        data = response.json()

        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]

        return f"The weather in {city} is {temp}°C with {condition}."

    except Exception as e:
        return f"Sorry, I couldn't fetch the weather for {city}. Error: {str(e)}"'''
    