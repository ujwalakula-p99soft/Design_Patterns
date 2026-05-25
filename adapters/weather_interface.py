from abc import ABC, abstractmethod


class WeatherService(ABC):

    @abstractmethod
    def get_weather(self):
        pass