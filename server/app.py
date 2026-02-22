from datetime import datetime

from flask import Flask, request
from markupsafe import escape
from werkzeug.wrappers import response

from weather import Weather

app = Flask(__name__)


@app.route("/")
def hello_world():
    name = request.args.get("name", "Flask")

    return f"<p>Hello, {escape(name)}!</p>"


# get the weather based on latitude/longitude, provided as comma-separated values
@app.route("/weather/<string:location>")
def weather(location):
    latitude: float = 0
    longitude: float = 0

    try:
        parsed = location.split(",")

        latitude = float(parsed[0])
        longitude = float(parsed[1])
    except ValueError:
        return f"<p>Invalid latitude/longitude format for {escape(location)}.</p>"

    weather = Weather(latitude, longitude)
    forecast = weather.get_weather()
    if forecast is None:
        return f"<p>Weather data not available for {escape(location)}.</p>"

    if forecast is not None:
        hourly_data = forecast.format_forecast()
        response_string = f"Hourly Forecast for {location} is: <br/>"
        for i in range(len(hourly_data)):
            response_string += f"{hourly_data[i]}<br/>"

        return response_string
    else:
        return f"<p>Weather data not available for {escape(location)}.</p>"
