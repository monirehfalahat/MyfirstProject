import requests

api_key = "e5e28cf032cd55efc5df976f33e61e9c"  # کلید API شما
base_url = "https://api.openweathermap.org/data/2.5/weather?"

city_name = input("Enter city name: ").strip()

if not city_name:
    print("Error: City name cannot be empty!")
    exit()

complete_url = f"{base_url}appid={api_key}&q={city_name}&units=metric"  # اضافه کردن `units=metric` برای دریافت دما به صورت سلسیوس
print("Request URL:", complete_url)

try:
    response = requests.get(complete_url)
    response.raise_for_status()  # بررسی خطاهای HTTP
    
    data = response.json()
    
    if data["cod"] == 200:
        print("\nWeather Data:")
        print(f"City: {data['name']}")
        print(f"Temperature: {data['main']['temp']}°C")  # دما به صورت سلسیوس
        print(f"Feels like: {data['main']['feels_like']}°C")  # دمای احساس شده
        print(f"Min/Max Temp: {data['main']['temp_min']}°C / {data['main']['temp_max']}°C")
        print(f"Weather: {data['weather'][0]['description']}")
        print(f"Humidity: {data['main']['humidity']}%")
    else:
        print(f"Error: {data['message']} (Code: {data['cod']})")

except requests.exceptions.RequestException as e:
    print("Failed to fetch weather data:", e)
except KeyError:
    print("Invalid response format from API.")
except Exception as e:
    print("An unexpected error occurred:", e)