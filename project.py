import calendar
cal = calendar.TextCalendar(calendar.MONDAY)
for month in range(1, 13):
    print(cal.formatmonth(2026, month))