from abc import ABC, abstractmethod


class ReportServiceProvider(ABC):
    @abstractmethod
    def get_report(self) -> str:
        ...
