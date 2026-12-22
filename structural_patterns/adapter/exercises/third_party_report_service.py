class ReportService:
    def get_csv_report(self) -> str:
        return (
            "id,name,sales,region\n"
            "1,Ahmed,1500.50,Cairo\n"
            "2,Sara,2300,Alexandria\n"
            "3,Omar,980.25,Giza\n"
        )