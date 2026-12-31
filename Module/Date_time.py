# day12_modules_imports4_datetime_module_today.py

# Setup (runs alone)
from datetime import date, timedelta  # take only these two tools

# 4. datetime module: today and date maths
today = date.today()             # today's real date
print("Today:", today)           # Output: Today: 2026-12-25 (your date differs)
print("After 7 days:", today + timedelta(days=7))  # Output: date 7 days later