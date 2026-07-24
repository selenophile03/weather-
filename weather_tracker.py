import os
import csv
import requests
from datetime import datetime
from dotenv import load_dotenv

# Load API key from the secret .env file
load_dotenv()

def log_weather_to_csv(city):
    api_key = os.getenv("WEATHER_API_KEY")
    base_url = "https://openweathermap.org"
    filename = "weather_history.csv"
    
    # Configure API parameters for metric units (Celsius)
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    
    try:
        # Fetch live data from the weather API
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Format and structure the data fields
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"].title()
        
        # Check if file exists to determine if we need to write headers
        file_exists = os.path.isfile(filename)
        
        # Append data row to the CSV file
        with open(filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Timestamp", "City", "Temperature (°C)", "Humidity (%)", "Condition"])
            
            writer.writerow([timestamp, city.title(), temp, humidity, condition])
            
        print(f"Successfully logged weather for {city.title()} to {filename}!")
        
    except requests.exceptions.HTTPError:
        print("Error: City not found or invalid API key.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    city_input = input("Enter city name to log: ")
    log_weather_to_csv(city_input)
