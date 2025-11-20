from django.shortcuts import render
import json
import urllib.request

def index(request):
    data={}
    show = False
    if request.method == 'POST':
        city = request.POST['city']
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid=9d874af616f73c89ac5e88e3aae7c24d"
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
            "show":True
        }
        show = True


    return render(request, 'index.html', {"show": show,"data":data})
