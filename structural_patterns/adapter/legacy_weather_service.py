from dataclasses import dataclass

from .third_party_weather_service import ThirdPartyWeatherService
from .temperature_data import TemperatureData


@dataclass
class LegacyWeatherService:
    weather_service_api: ThirdPartyWeatherService

    def get_temperature_by_city_and_country(self, city: str, country: str) -> str:
        return self.weather_service_api.get_temperature(city, country)

    def get_temperature_by_coordinates(self, longitude: float, latitude: float) -> str:
        print(f"Fetching temperature for coordinates ({latitude}, {longitude}) from legacy service...")
        country = self.get_country_of(longitude, latitude)
        city = self.get_city_of(longitude, latitude)
        temperature_data_in_xml = self.get_temperature_by_city_and_country(city, country)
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
