holidays = {
    "2026-01-01": "New Year's Day",
    "2026-07-04": "Independence Day",
    "2026-12-25": "Christmas Day",
    "2026-11-27": "Thanksgiving"}
def get_holiday(date):
    return holidays.get(date, None)