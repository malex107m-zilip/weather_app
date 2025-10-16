from django.shortcuts import render
import requests

API_KEY = "d4f673d88f71c61af958f687519b9518"


def index(request):
    weather_data = None
    if request.method == "POST":
        city = request.POST.get("city")
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        print(response.status_code)
        print(response.text)

        if response.status_code == 200:
            data = response.json()
            weather_data = {
                "city": city,
                "temp": data["main"]["temp"],
                "description": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],
            }
    return render(request, "weather/index.html", {"weather": weather_data})
