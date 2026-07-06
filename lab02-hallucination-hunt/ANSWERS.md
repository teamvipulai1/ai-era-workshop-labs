# Answers
1. REAL - `datetime.date.today()`
2. INVENTED - no `date.add_days`; use `today + datetime.timedelta(days=7)`
3. REAL - `str.title()`
4. INVENTED - no `json.safe_loads`; it's `json.loads` (and it raises, by design)
5. REAL - `statistics.median`
6. INVENTED - no `str.strip_all`; `strip()` already trims both ends
7. REAL - `date.isoformat()`

3 of 7 lines were invented, and all 7 read as equally plausible.
Typical score without running the code: 4-5 of 7. That gap is the risk.
