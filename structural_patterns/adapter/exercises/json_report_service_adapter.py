import json
import csv
import io

from dataclasses import dataclass

from .report_service_provider import ReportServiceProvider
from .third_party_report_service import ReportService


@dataclass
class JSONReportServiceAdapter(ReportServiceProvider):
    report_service: ReportService
    
    def get_report(self) -> str:
        csv_data = self.report_service.get_csv_report()
        rows = self._parse_csv(csv_data)
        return json.dumps(rows, ensure_ascii=False)

    @classmethod
    def _parse_csv(cls, csv_data: str) -> list[dict]:
        reader = csv.DictReader(io.StringIO(csv_data))
        return [{key: cls._cast(value) for key, value in row.items()} for row in reader]

    @staticmethod
    def _cast(value: str):
        for type_ in (int, float):
            try:
                return type_(value)
            except ValueError:
                continue
        return value
