# Aktenfach

Kleine Webanwendung mit Django, um gescannte Dokumente abzulegen und wiederzufinden.

- Login und geschützte Dateien
- Upload von PDF, JPG und PNG
- Suche nach Name oder nationaler ID
- Ablageort des Originals
- Löschen von Dokumenten

## Start

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Übungsprojekt, mit Hilfe von KI entstanden. Nicht für echte Dokumente gedacht.
