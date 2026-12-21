from .weather_service_adapter import WeatherServiceAdapter
from .legacy_weather_service import LegacyWeatherService
from .temperature_data import TemperatureData


class WeatherServiceAdaptee(WeatherServiceAdapter):
    def __init__(self, legacy_weather_service: LegacyWeatherService):
        self.legacy_weather_service = legacy_weather_service

    def get_temperature(self, longitude: float, latitude: float) -> str:
        print(f"Fetching temperature for coordinates ({latitude}, {longitude}) from legacy service...")
        country = self.get_country_of(longitude, latitude)
        city = self.get_city_of(longitude, latitude)
        temperature_data_in_xml = self.legacy_weather_service.get_temperature(city, country)
        return self.convert_data_into_json_format(temperature_data_in_xml)

    def get_country_of(self, longitude: float, latitude: float) -> str:
        print(f"Fetching country for coordinates ({latitude}, {longitude}) ...")
        return "Simulated Country"

    def get_city_of(self, longitude: float, latitude: float) -> str:
        print(f"Fetching city for coordinates ({latitude}, {longitude}) ...")
        return "Simulated City"

    def convert_data_into_json_format(self, data: str) -> TemperatureData:
        print("Converting data into JSON format...")
        return TemperatureData(temperature_data=f"Converted JSON data from: {data.replace('XML', 'JSON')}")
