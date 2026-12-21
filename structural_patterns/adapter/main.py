from .third_party_weather_service import ThirdPartyWeatherService
from .legacy_weather_service import LegacyWeatherService
from .temperature_data import TemperatureData
from .weather_service_adaptee import WeatherServiceAdaptee

if __name__ == "__main__":
    third_party_service = ThirdPartyWeatherService()
    legacy_service = LegacyWeatherService(weather_service_api=third_party_service)

    longitude = -74.0060
    latitude = 40.7128
    temperature_by_coordinates: TemperatureData = WeatherServiceAdaptee(legacy_service).get_temperature(longitude, latitude)
    print(f"Temperature by coordinates: {temperature_by_coordinates.get_temperature_data()}")