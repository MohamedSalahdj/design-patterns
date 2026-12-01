from .third_party_weather_service import ThirdPartyWeatherService
from .legacy_weather_service import LegacyWeatherService
from .temperature_data import TemperatureData

if __name__ == "__main__":
    third_party_service = ThirdPartyWeatherService()
    legacy_service = LegacyWeatherService(weather_service_api=third_party_service)

    # Fetch temperature by city and country
    city = "New York"
    country = "USA"
    temperature_by_city_country = legacy_service.get_temperature_by_city_and_country(city, country)
    print(f"Temperature by city and country: {temperature_by_city_country}")
    
    print("-" * 50)
    
    # Fetch temperature by coordinates
    longitude = -74.0060
    latitude = 40.7128
    temperature_by_coordinates: TemperatureData = legacy_service.get_temperature_by_coordinates(longitude, latitude)
    print(f"Temperature by coordinates: {temperature_by_coordinates.get_temperature_data()}")