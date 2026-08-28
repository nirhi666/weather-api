import requests

# Ask user for a location
city = input("Enter a city: ")

# Step 1: Find coordinates using Open-Meteo Geocoding API
geo_url = "https://geocoding-api.open-meteo.com/v1/search"

geo_response = requests.get(
    geo_url,
    params={
        "name": city,
        "count": 1
    }
)

geo_data = geo_response.json()

if "results" not in geo_data:
    print("Location not found.")
    exit()

location = geo_data["results"][0]

latitude = location["latitude"]
longitude = location["longitude"]
country = location.get("country", "Unknown")

# Step 2: Get current weather
weather_url = "https://api.open-meteo.com/v1/forecast"

weather_response = requests.get(
    weather_url,
    params={
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": True
    }
)

weather_data = weather_response.json()

current_weather = weather_data["current_weather"]

temperature = current_weather["temperature"]
windspeed = current_weather["windspeed"]

# Step 3: Display results
print("\nWeather Information")
print("-------------------")
print(f"Location: {city}, {country}")
print(f"Latitude: {latitude}")
print(f"Longitude: {longitude}")
print(f"Temperature: {temperature} °C")
print(f"Wind Speed: {windspeed} km/h")