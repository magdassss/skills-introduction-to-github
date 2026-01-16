import requests

import matplotlib.pyplot as plt

# Replace with your OpenWeatherMap API key
API_KEY = '4c737696e39caf0d1717fb717153ee2a'  # Replace with your valid OpenWeatherMap API key
CITY = 'Edinburgh'
URL = f'http://api.openweathermap.org/data/2.5/forecast?q={CITY}&units=metric&appid={API_KEY}'

def fetch_weather_data():
    response = requests.get(URL)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to fetch weather data. Status code: {response.status_code}, Response: {response.text}")
        return None

def parse_weather_data(data):
    dates = []
    temperatures = []
    for entry in data['list']:
        dates.append(entry['dt_txt'])
        temperatures.append(entry['main']['temp'])
    return dates, temperatures

def plot_weather(dates, temperatures):
    plt.figure(figsize=(10, 5))
    plt.plot(dates, temperatures, marker='o')
    plt.title(f'Weekly Weather Forecast for {CITY}')
    plt.xlabel('Date and Time')
    plt.ylabel('Temperature (°C)')
    plt.xticks(rotation=45, fontsize=8)
    plt.tight_layout()
    try:
        plt.show()
    except Exception as e:
        print(f"An error occurred while displaying the plot: {e}")

def main():
    data = fetch_weather_data()
    if data:
        dates, temperatures = parse_weather_data(data)
        plot_weather(dates[:7], temperatures[:7])  # Plot for the first 7 data points

if __name__ == "__main__":
    main()