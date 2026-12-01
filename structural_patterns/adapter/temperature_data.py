from dataclasses import dataclass

@dataclass
class TemperatureData:
    temperature_data: str

    def get_temperature_data(self) -> str:
        return self.temperature_data