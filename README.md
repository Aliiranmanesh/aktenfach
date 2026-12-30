# Aktenfach

Kleines Übungsprojekt mit Django: gescannte Dokumente hochladen und über Name oder nationale ID wiederfinden.

## Funktionen

- Anmeldung, Dateien sind nur nach dem Login sichtbar
- Upload von PDF, JPG und PNG
- Suche, auch mit persischen und arabischen Ziffern
- Ablageort des Originals auf Papier

## Start

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Tests: `python manage.py test`

## Hinweis

Ein großer Teil des Codes ist mit Hilfe von KI entstanden. Ich nutze das Projekt, um Django besser zu lernen, und entwickle es Schritt für Schritt weiter. Es ist nicht für echte Dokumente gedacht.
