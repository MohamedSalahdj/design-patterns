from .report_service_adapter import ReportServiceAdapter


class DashboardService:
    def __init__(self, provider: ReportServiceAdapter):
        self._provider = provider

    def display(self) -> None:
        return self._provider.get_report()
