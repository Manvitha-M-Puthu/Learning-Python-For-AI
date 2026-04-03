"""
Weather App

This script fetches current weather or past 7 days weather data for a given city
using Open-Meteo API and Nominatim for geocoding. It can display current temperature
or plot historical data and save to CSV and chart.
"""

import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os


def get_coordinates(city):
    """
    Fetches the latitude and longitude of a given city using the Nominatim API.

    Args:
        city (str): The name of the city to search for.

    Returns:
        tuple or str: A tuple (latitude, longitude) if the city is found,
                      otherwise "City not found".
    """
    headers = {
        "User-Agent": "my-weather-app"  # REQUIRED
    }
    response = requests.get(
        f"https://nominatim.openstreetmap.org/search?q={city}&format=json",
        headers=headers,
        timeout=10,
    )
    print(f"Fetching Latitude and Longitude of {city}")

    data = response.json()
    if not data:
        return "City not found"
    print(f"Successfully fetched Coordinates of {city}")

    lat = data[0]["lat"]
    lon = data[0]["lon"]

    return lat, lon


def get_weather(city):
    """
    Fetches the current temperature for a given city.

    Args:
        city (str): The name of the city.

    Returns:
        float or str: The current temperature in Celsius if available,
                      otherwise an error message.
    """
    coords = get_coordinates(city)
    if coords == "City not found":
        return "City not found"

    lat, lon = coords
    conditions = requests.get(
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    ).json()

    current = conditions.get("current_weather")
    if not current or "temperature" not in current:
        return "Weather data unavailable"

    return current["temperature"]


def plot_temp(df, city):
    """
    Plots the temperature data (max and min) for the past 7 days and saves the chart.

    Args:
        df (pd.DataFrame): DataFrame containing date, max_temp, min_temp.
        city (str): The name of the city for the plot title.
    """
    plt.figure(figsize=(10, 6))
    plt.plot(df["date"], df["max_temp"], marker="o", label="Max Temp")
    plt.plot(df["date"], df["min_temp"], marker="o", label="Min Temp")

    # Add labels and title
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.title(f"{city} Weather - Past 7 Days")
    plt.legend()

    # Rotate x-axis labels for readability
    plt.xticks(rotation=45)
    plt.tight_layout()
    if not os.path.exists("charts"):
        os.makedirs("charts")
    # Save the plot
    plt.savefig(f"charts/{city}_weather_chart.png")
    plt.show()


def save_data(df, city):
    """
    Saves the weather data DataFrame to a CSV file.

    Args:
        df (pd.DataFrame): DataFrame containing the weather data.
        city (str): The name of the city for the filename.
    """
    if not os.path.exists("data"):
        os.makedirs("data")

    # Save to CSV
    df.to_csv(f"data/{city}_weather.csv", index=False)
    print(f"Data saved to data/{city}_weather.csv")


def get_weather_past(city):
    """
    Fetches past 7 days weather data, plots it, and saves to CSV and chart.

    Args:
        city (str): The name of the city.
    """
    today = datetime.now()
    week_ago = today - timedelta(days=7)

    start_date = week_ago.strftime("%Y-%m-%d")
    end_date = today.strftime("%Y-%m-%d")

    coords = get_coordinates(city)
    if coords == "City not found":
        print("City not found")
        return

    lat, lon = coords

    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
    response = requests.get(url).json()

    data = response["daily"]
    df = pd.DataFrame(
        {
            "date": data["time"],
            "max_temp": data["temperature_2m_max"],
            "min_temp": data["temperature_2m_min"],
        }
    )
    df["date"] = pd.to_datetime(df["date"])

    plot_temp(df, city)
    save_data(df, city)


if __name__ == "__main__":
    city = input("Please enter the name of the City: ")
    choice = int(
        input(
            "Do you want to fetch today's weather(0) or 7 days Past Weather(1)? Enter your choice: "
        )
    )

    if choice == 0:
        temperature = get_weather(city.strip())
        if isinstance(temperature, (int, float)):
            print(f"The temperature in {city.strip()} is {temperature}°C")
        else:
            print(temperature)
    elif choice == 1:
        get_weather_past(city.strip())
    else:
        print("Please enter a Valid choice")
