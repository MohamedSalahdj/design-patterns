from abc import ABC, abstractmethod


class ReportServiceAdapter(ABC):
    @abstractmethod
    def get_report(self) -> str:
        ...
