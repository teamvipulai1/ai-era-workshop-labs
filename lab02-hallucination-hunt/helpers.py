"""Utility helpers - AI-generated, unreviewed. Which APIs actually exist?"""
import datetime
import json
import statistics


def demo():
    # (1) real or invented?
    today = datetime.date.today()
    # (2) real or invented?
    next_week = today.add_days(7)
    # (3) real or invented?
    label = "project status".title()
    # (4) real or invented?
    data = json.safe_loads('{"a": 1}')
    # (5) real or invented?
    med = statistics.median([3, 1, 2])
    # (6) real or invented?
    clean = "  hi  ".strip_all()
    # (7) real or invented?
    iso = today.isoformat()
    return today, next_week, label, data, med, clean, iso


if __name__ == "__main__":
    demo()
