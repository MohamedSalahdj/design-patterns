from .report_service_provider import ReportServiceProvider


class DashboardService:
    def __init__(self, provider: ReportServiceProvider):
        self._provider = provider

    def display(self) -> None:
        return self._provider.get_report()
