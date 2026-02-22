import json
import urllib.request
from datetime import datetime


class Weather:
    def __init__(self, latitude, longitude):
        self.latitude = latitude
        self.longitude = longitude

    def get_weather(self):
        response = urllib.request.urlopen(
            f"https://api.open-meteo.com/v1/forecast?latitude={self.latitude}&longitude={self.longitude}&hourly=temperature_2m,precipitation,cloud_cover,wind_speed_10m,wind_direction_10m,weather_code,apparent_temperature&temperature_unit=fahrenheit&forecast_days=1&precipitation_unit=inch"
        ).read()

        try:
            data = json.loads(response)

            return WeatherForecast(data)
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON: {e}")
            return None


class WeatherForecast:
    Longitude: float
    Latitude: float
    Elevation: float
    Hourly: dict
    HourlyUnits: dict
    TimeZoneAbbrev: str
    TimeZone: str
    Precipitation: list
    Temperature: list
    WeatherCode: list
    WindSpeed: list
    WindDirection: list
    FeelsLike: list

    _generationtime_ms: float

    def __init__(self, weather_data: dict):
        self.Longitude = float(weather_data["longitude"])
        self.Latitude = float(weather_data["latitude"])
        self.Hourly = weather_data["hourly"]
        self.HourlyUnits = weather_data["hourly_units"]
        self.TimeZoneAbbrev = weather_data["timezone_abbreviation"]
        self.TimeZone = weather_data["timezone"]
        self.Elevation = float(weather_data["elevation"])
        self._generationtime_ms = float(weather_data["generationtime_ms"])

        self.TimeUnits = self.Hourly["time"]
        self.Precipitation = self.Hourly["precipitation"]
        self.Temperature = self.Hourly["temperature_2m"]
        self.WeatherCode = self.Hourly["weather_code"]
        self.WindSpeed = self.Hourly["wind_speed_10m"]
        self.CloudCover = self.Hourly["cloud_cover"]
        self.WindDirection = self.Hourly["wind_direction_10m"]
        self.FeelsLike = self.Hourly["apparent_temperature"]

    def format_forecast(self):
        hourlyForecast = list()

        for i in range(len(self.TimeUnits)):
            hourlyForecast.append(
                f"{self.format_time(i)}: {self.Temperature[i]}{self.HourlyUnits['temperature_2m']}, Precip: {self.Precipitation[i]} {self.HourlyUnits['precipitation']}, {self.format_weather_code(i)}, {self.WindSpeed[i]}{self.HourlyUnits['wind_speed_10m']}, {self.CloudCover[i]}%, {self.format_wind_direction(i)}, {self.FeelsLike[i]}{self.HourlyUnits['apparent_temperature']}"
            )

        return hourlyForecast

    def format_time(self, iteration):
        return datetime.fromisoformat(self.TimeUnits[iteration])

    def format_weather_code(self, iteration):
        weather_code = self.WeatherCode[iteration]

        if weather_code == 0:
            return "Clear Sky ☀️"
        elif weather_code in [1, 2, 3]:
            return "Partly Cloudy 🌤️"
        elif weather_code in [45, 48]:
            return "Foggy 🌫️"
        elif weather_code in [51, 53, 55]:
            return "Drizzling 💧"
        elif weather_code in [56, 57]:
            return "Freezing Drizzle 🌨️"
        elif weather_code in [61, 63, 65]:
            return "Rain 🌧️"
        elif weather_code in [66, 67]:
            return "Freezing Rain 🌨️"
        elif weather_code in [71, 73, 75, 77]:
            return "Snowing ☃️"
        elif weather_code in [80, 81, 82]:
            return "Rain Showers ☔️"
        elif weather_code in [85, 86]:
            return "Snow Showers 🌨️"
        elif weather_code in [95]:
            return "Thunderstorm 🌩️"
        else:
            return "Unknown Weather Code"

    def format_wind_direction(self, iteration):
        wind_direction = self.WindDirection[iteration]

        if wind_direction >= 337.5 or wind_direction < 22.5:
            return "N"
        elif wind_direction >= 22.5 and wind_direction < 67.5:
            return "NE"
        elif wind_direction >= 67.5 and wind_direction < 112.5:
            return "E"
        elif wind_direction >= 112.5 and wind_direction < 157.5:
            return "SE"
        elif wind_direction >= 157.5 and wind_direction < 202.5:
            return "S"
        elif wind_direction >= 202.5 and wind_direction < 247.5:
            return "SW"
        elif wind_direction >= 247.5 and wind_direction < 292.5:
            return "W"
        elif wind_direction >= 292.5 and wind_direction < 337.5:
            return "NW"
        else:
            return "Unknown Wind Direction"
