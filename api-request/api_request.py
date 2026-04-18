import requests

api_key = "7e270fe419182a5b3feac58a1f4af5d7"
api_url = f"https://api.weatherstack.com/current?access_key={api_key}&query=New York"

def fetch_data():
    print("Fetching weather data from Weather API...")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully.")
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise

#fetch_data()

# def mock_fetch_data():
#     return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2026-03-01 18:22', 'localtime_epoch': 1772389320, 'utc_offset': '-5.0'}, 'current': {'observation_time': '11:22 PM', 'temperature': 4, 'weather_code': 113, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0008_clear_sky_night.png'], 'weather_descriptions': ['Clear '], 'astro': {'sunrise': '06:30 AM', 'sunset': '05:48 PM', 'moonrise': '03:57 PM', 'moonset': '05:38 AM', 'moon_phase': 'Waxing Gibbous', 'moon_illumination': 93}, 'air_quality': {'co': '188.85', 'no2': '21.85', 'o3': '70', 'so2': '3.25', 'pm2_5': '7.95', 'pm10': '8.75', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 22, 'wind_degree': 344, 'wind_dir': 'NNW', 'pressure': 1027, 'precip': 0, 'humidity': 30, 'cloudcover': 0, 'feelslike': 0, 'uv_index': 0, 'visibility': 16, 'is_day': 'no'}}