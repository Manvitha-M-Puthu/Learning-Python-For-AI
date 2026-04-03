# Python Weather App

## Introduction

Welcome to the Python Weather App! This is a beginner-friendly project that teaches you how to build a simple weather application using Python. You'll learn about APIs, data processing, plotting, and more. The app can fetch the current temperature for a city or display a 7-day weather history with charts and CSV data.

## Prerequisites

Before starting, make sure you have the following:

- **Python 3.8 or higher**: Download from [python.org](https://www.python.org/downloads/).
- **A code editor**: We recommend Visual Studio Code (VS Code), which is free and powerful.
- **Basic knowledge**: No prior Python experience is needed, but familiarity with basic programming concepts helps.

## Step 1: Setting Up Your Workspace

1. **Install VS Code**: If you don't have it, download and install from [code.visualstudio.com](https://code.visualstudio.com/).

2. **Create a Project Folder**:
   - Open VS Code.
   - Go to `File > Open Folder` (or `File > New Window`).
   - Create a new folder called `python-weather-app` and open it in VS Code.

3. **Create the Project Files**:
   - In the Explorer panel (left sidebar), right-click and select `New File`.
   - Name it `get_weather.py` and copy the code from the repository.
   - Create `requirements.txt` with the following content:
     ```
     requests
     pandas
     matplotlib
     ```

## Step 2: Creating a Virtual Environment

A virtual environment keeps your project's dependencies separate from your system's Python installation. This is a best practice to avoid conflicts.

1. **Open the Terminal in VS Code**:
   - Go to `View > Terminal` or press `Ctrl + `` (backtick).

2. **Create the Virtual Environment**:
   - Run: `python -m venv .venv`
   - This creates a folder `.venv` in your project directory.

3. **Activate the Virtual Environment**:
   - On macOS/Linux: `source .venv/bin/activate`
   - On Windows: `.venv\Scripts\activate`
   - You should see `(.venv)` at the start of your terminal prompt.

4. **Deactivate When Done**:
   - Run: `deactivate`

## Step 3: Installing Dependencies

With the virtual environment activated:

1. **Install the Packages**:
   - Run: `pip install -r requirements.txt`
   - This installs `requests` (for API calls), `pandas` (for data handling), and `matplotlib` (for plotting).

2. **Verify Installation**:
   - Run: `pip list`
   - You should see the installed packages.

## Step 4: Running the Project

1. **Ensure Virtual Environment is Activated**:
   - If not, activate it as in Step 2.

2. **Run the Script**:
   - In the terminal: `python get_weather.py`

3. **Interact with the App**:
   - Enter a city name (e.g., "London").
   - Choose 0 for current weather or 1 for 7-day history.
   - For option 1, it will create `data/` and `charts/` folders with CSV and PNG files.

## Understanding the Code

Here's a breakdown of the main components:

- **`get_coordinates(city)`**: Uses the Nominatim API to get latitude and longitude for a city.
- **`get_weather(city)`**: Fetches current temperature using Open-Meteo API.
- **`get_weather_past(city)`**: Gets 7 days of weather data, creates a DataFrame, plots it, and saves files.
- **`plot_temp(df, city)`**: Plots max/min temperatures and saves a chart.
- **`save_data(df, city)`**: Saves data to CSV.

The script uses free APIs, so no API keys are needed. It handles errors like invalid cities.

## Next Steps

- **Experiment**: Try modifying the code, e.g., add more weather data or improve the plot.
- **Learn More**: Check out Python documentation for libraries used.
- **Contribute**: If you find bugs or improvements, feel free to suggest changes.

Happy coding! If you have questions, refer to Python's official docs or community forums.