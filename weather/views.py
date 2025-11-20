from django.shortcuts import render
import json
import urllib.request
import os
from dotenv import load_dotenv

# Load .env values
load_dotenv()

def index(request):
    data = {}
    show = False

    if request.method == 'POST':
        city = request.POST['city']

        # Get API key from environment variable
        api_key = os.getenv("OPENWEATHER_API_KEY")

        # (Optional): safety check if key missing
        if not api_key:
            return render(request, "index.html", {
                "error": "API Key not found. Please set OPENWEATHER_API_KEY in your .env file."
            })

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        res = urllib.request.urlopen(url).read()
        json_data = json.loads(res)

        weather_main = json_data['weather'][0]['main']

        # icon selection
        if weather_main == "Clouds":
            icon = "clouds.png"
        elif weather_main == "Clear":
            icon = "clear.png"
        elif weather_main == "Rain":
            icon = "rain.png"
        elif weather_main == "Drizzle":
            icon = "drizzle.png"
        elif weather_main == "Snow":
            icon = "snow.png"
        elif weather_main in ["Mist", "Fog", "Haze"]:
            icon = "mist.png"
        else:
            icon = "clear.png"

        # Temperature in Celsius
        temp_c = json_data['main']['temp'] - 273.15

        # Wind in km/h
        wind_kmh = json_data['wind']['speed'] * 3.6

        data = {
            "city": json_data['name'],
            "country": json_data['sys']['country'],
            "coordinate": f"{json_data['coord']['lon']}, {json_data['coord']['lat']}",
            "temp": f"{temp_c:.2f}°C",
            "pressure": json_data['main']['pressure'],
            "humidity": json_data['main']['humidity'],
            "wind_speed": f"{wind_kmh:.2f} km/h",
            "icon": icon,
            "show": True
        }

        show = True

    return render(request, 'index.html', {"show": show, "data": data})
