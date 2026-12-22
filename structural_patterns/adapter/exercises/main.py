from .third_party_report_service import ReportService
from .json_report_service_adapter import JSONReportServiceAdapter
from .dashboard_service import DashboardService


if __name__ == "__main__":
    adapter = JSONReportServiceAdapter(ReportService())
    dashboard = DashboardService(adapter)
    print(dashboard.display())
