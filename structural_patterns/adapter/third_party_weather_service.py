class ThirdPartyWeatherService:
    def get_temperature(self, city: str, country: str) -> str:
        print(f"Fetching temperature for {city}, {country} from third-party service...")
        return f"Temperature value for {city}, {country} in XML Format"  # Simulated temperature value
    