from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import requests

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

WEATHER_API_KEY = "3f3367b0d36b45d2ad494939260910"  # Replace with your WeatherAPI key


@app.get("/", response_class=HTMLResponse)
def home(req: Request):
    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={"error": None},
    )


@app.post("/login", response_class=HTMLResponse)
def login(req: Request, username: str = Form(...), password: str = Form(...)):
    clean_user = username.strip()
    if not clean_user or not password.strip():
        return templates.TemplateResponse(
            request=req,
            name="home.html",
            context={"error": "Please enter both username and password."},
        )
    return templates.TemplateResponse(
        request=req,
        name="location.html",
        context={"username": clean_user, "error": None},
    )


@app.get("/search", response_class=HTMLResponse)
def search_page(req: Request, username: str = "Guest"):
    return templates.TemplateResponse(
        request=req,
        name="location.html",
        context={"username": username, "error": None},
    )


@app.post("/weather_data", response_class=HTMLResponse)
def location(req: Request, location: str = Form(...), username: str = Form("Guest")):
    clean_location = location.strip()
    if not clean_location:
        return templates.TemplateResponse(
            request=req,
            name="location.html",
            context={"username": username, "error": "Please enter a valid city or location."},
        )

    query_params = {
        "key": WEATHER_API_KEY,
        "q": clean_location,
        "aqi": "yes",
    }

    try:
        response = requests.get(
            "https://api.weatherapi.com/v1/current.json",
            params=query_params,
            timeout=10,
        )
        data = response.json()
    except requests.RequestException:
        return templates.TemplateResponse(
            request=req,
            name="location.html",
            context={
                "username": username,
                "error": "Network error while contacting WeatherAPI. Please try again.",
            },
        )

    if "error" in data:
        api_msg = data["error"].get("message", "Unable to fetch weather for that location.")
        return templates.TemplateResponse(
            request=req,
            name="location.html",
            context={"username": username, "error": api_msg},
        )

    # Map US-EPA Air Quality Index (1-6) to readable labels
    aqi_labels = {
        1: ("Good", "aqi-good"),
        2: ("Moderate", "aqi-moderate"),
        3: ("Unhealthy for Sensitive Groups", "aqi-sensitive"),
        4: ("Unhealthy", "aqi-unhealthy"),
        5: ("Very Unhealthy", "aqi-very-unhealthy"),
        6: ("Hazardous", "aqi-hazardous"),
    }
    air_quality = data.get("current", {}).get("air_quality", {})
    epa_index = air_quality.get("us-epa-index", 1)
    aqi_text, aqi_class = aqi_labels.get(epa_index, ("Good", "aqi-good"))

    return templates.TemplateResponse(
        request=req,
        name="data.html",
        context={
            "weather": data,
            "username": username,
            "aqi_text": aqi_text,
            "aqi_class": aqi_class,
        },
    )