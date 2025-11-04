import requests
from django.shortcuts import render
from datetime import datetime

def index(request):
    weather_data = {}
    city = ""

    if request.method == 'POST':
        city = request.POST.get('city', '').strip()
    elif request.method == 'GET' and 'city' in request.GET:
        city = request.GET.get('city', '').strip()

    if city:
        api_key = 'b7241ba6744cf639b4ae04356e339c84'
        url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric'

        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            weather_data = {
                'city': data['name'],
                'temperature': data['main']['temp'],
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['icon'],
                'day': datetime.now().strftime('%A')
            }
        else:
            weather_data = {'error': 'City not found!'}

    return render(request, 'weatherapp/index.html', {'weather': weather_data})