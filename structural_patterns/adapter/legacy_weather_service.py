from dataclasses import dataclass

from .third_party_weather_service import ThirdPartyWeatherService


@dataclass
class LegacyWeatherService:
    weather_service_api: ThirdPartyWeatherService

    def get_temperature(self, city: str, country: str) -> str:
        return self.weather_service_api.get_temperature(city, country)
