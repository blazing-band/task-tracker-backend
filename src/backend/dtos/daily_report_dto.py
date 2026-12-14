from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class DailyReportTaskDto:
    name: str
    text: str
    status: str
    timestamp: str


@dataclass(frozen=True, slots=True, kw_only=True)
class DailyReportDto:
    user_email: str
    tasks: list[DailyReportTaskDto]
