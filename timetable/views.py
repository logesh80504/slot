from django.shortcuts import render


PERIODS = [
    {"name": "Period 1", "time": "8:00 - 8:50"},
    {"name": "Period 2", "time": "8:50 - 9:40"},
    {"name": "Break", "time": "9:40 - 10:00", "kind": "break"},
    {"name": "Period 3", "time": "10:00 - 10:50"},
    {"name": "Period 4", "time": "10:50 - 11:40"},
    {"name": "Lunch", "time": "11:40 - 12:30", "kind": "break"},
    {"name": "Period 5", "time": "12:30 - 1:20"},
    {"name": "Period 6", "time": "1:20 - 2:10"},
    {"name": "Period 7", "time": "2:10 - 3:00"},
]

# Replace these example subjects and periods with the values in your semester plan.
SCHEDULE = [
    {"day": "Monday", "short": "MON", "slots": [
        ("HTML & CSS", "WEB"), ("Mathematics", "MATH"), None,
        ("Data Structures", "DS"), ("JavaScript", "JS"), None,
        ("Web Lab", "LAB"), ("Web Lab", "LAB"), ("Library", "LIB"),
    ]},
    {"day": "Tuesday", "short": "TUE", "slots": [
        ("Python", "PY"), ("Database Systems", "DBMS"), None,
        ("HTML & CSS", "WEB"), ("Communication Skills", "CS"), None,
        ("Data Structures", "DS"), ("Project Work", "PRJ"), ("Project Work", "PRJ"),
    ]},
    {"day": "Wednesday", "short": "WED", "slots": [
        ("JavaScript", "JS"), ("Python", "PY"), None,
        ("Database Systems", "DBMS"), ("Mathematics", "MATH"), None,
        ("Web Lab", "LAB"), ("Web Lab", "LAB"), ("Mentor Hour", "MH"),
    ]},
    {"day": "Thursday", "short": "THU", "slots": [
        ("Data Structures", "DS"), ("HTML & CSS", "WEB"), None,
        ("Python", "PY"), ("Database Systems", "DBMS"), None,
        ("Mathematics", "MATH"), ("JavaScript", "JS"), ("Library", "LIB"),
    ]},
    {"day": "Friday", "short": "FRI", "slots": [
        ("Communication Skills", "CS"), ("Mathematics", "MATH"), None,
        ("Data Structures", "DS"), ("Python", "PY"), None,
        ("Project Work", "PRJ"), ("Project Work", "PRJ"), ("Sports", "SP"),
    ]},
]


def index(request):
    rows = []
    for day in SCHEDULE:
        cells = []
        for period, item in zip(PERIODS, day["slots"]):
            if period.get("kind") == "break":
                cells.append({"kind": "break", "label": period["name"]})
            elif item is None:
                cells.append({"kind": "free", "label": "Free"})
            else:
                subject, code = item
                cells.append({"kind": "class", "subject": subject, "code": code})
        rows.append({"day": day["day"], "short": day["short"], "cells": cells})

    return render(request, "timetable/index.html", {"periods": PERIODS, "rows": rows})
