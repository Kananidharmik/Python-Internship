import requests

def get_weather(city, api_key):
    try:
        # OpenWeatherMap API endpoint
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        
        response = requests.get(url)
        data = response.json()

        if data["cod"] != 200:
            print("Error:", data["message"])
            return

        # Extract data
        temp = data["main"]["temp"]
        condition = data["weather"][0]["description"].title()
        humidity = data["main"]["humidity"]

        print(f"\nWeather in {city.title()}:")
        print(f"Temperature: {temp}°C")
        print(f"Condition: {condition}")
        print(f"Humidity: {humidity}%")

    except Exception as e:
        print("Error:", e)


# Main program
if __name__ == "__main__":
    api_key = "YOUR_API_KEY_HERE"  # Replace with your OpenWeatherMap API key
    city = input("Enter city name: ")
    get_weather(city, api_key)
