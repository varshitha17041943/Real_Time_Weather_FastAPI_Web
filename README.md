# SkyCast — Real-Time Weather & AQI Web Application

A full-stack weather forecasting web application built with **Python, FastAPI, Requests, Jinja2, HTML, and CSS** that integrates with the WeatherAPI REST service to display live meteorological metrics and Air Quality Index (AQI) breakdowns.

## Features

- **User Login Flow:** Clean login screen leading to a personalized city search dashboard.
- **Live Global Weather Data:** Displays temperature (°C and °F), "feels like" temperature, weather condition icons, humidity, wind speed/direction, atmospheric pressure, visibility, and UV index.
- **Air Quality Index (AQI) Breakdown:** Displays US-EPA air quality status badges (`Good`, `Moderate`, `Unhealthy`, etc.) alongside `PM2.5`, `PM10`, `CO`, `NO₂`, and `O₃` concentrations.
- **Quick City Presets & Error Handling:** One-click popular city searches and graceful validation for invalid locations or API errors.

## Tech Stack

- **Backend:** Python, FastAPI, Requests
- **External API:** WeatherAPI (`current.json` with AQI enabled)
- **Frontend:** Jinja2 Templates, HTML5, CSS3

## How to Get a Free WeatherAPI Key

1. Visit [WeatherAPI Signup](https://www.weatherapi.com/signup.aspx) and register for a free account (or log in at [weatherapi.com](https://www.weatherapi.com/)).
2. Once logged in, navigate to your **Dashboard**.
3. Copy the **API Key** displayed at the top of your dashboard.
4. Open `weather.py` in this project and replace `"YOUR_WEATHER_API_KEY"` with your copied key:
   ```python
   WEATHER_API_KEY = "your_copied_api_key_here"
   ```

## Setup & Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/varshitha17041943/weather_fastapi_project.git](https://github.com/varshitha17041943/weather_fastapi_project.git)
   cd weather_fastapi_project
   ```

2. **Create and activate a virtual environment & install dependencies:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Configure your API key:**
   Follow the **How to Get a Free WeatherAPI Key** steps above to add your key to `weather.py`.

4. **Run the application:**
   ```bash
   uvicorn weather:app --reload
   ```
   Open `http://127.0.0.1:8000` in your browser.