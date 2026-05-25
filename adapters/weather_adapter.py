from .weather_interface import WeatherService
from .external_service import ExternalWeatherAPI


class WeatherAdapter(WeatherService):

    def __init__(self):

        self.external_api=ExternalWeatherAPI()

    def get_weather(self):

        data=self.external_api.get_data()

        return {
            "temperature":data["temp"],
            "location":data["cityName"]
        }