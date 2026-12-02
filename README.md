# Ex 04: Semester Slot Timetable

A Django project for displaying a weekly semester timetable.

## Project source

Download [the complete Django source archive](slot-timetable-source.zip) and extract it. The archive contains the project, app, HTML template, CSS, logo, and requirements file.

## Run locally

```powershell
cd slot-timetable
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. The timetable uses editable example subjects and period times; replace them in `timetable/views.py` with your official semester schedule before submitting it as a personal timetable.

## Template

Started from [pandiyang123/slot](https://github.com/pandiyang123/slot).
