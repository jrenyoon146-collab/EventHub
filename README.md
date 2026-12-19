# EventHub Django Practice Starter

This is a learning scaffold for the DTI412 EventHub practical. It is intentionally
incomplete: fill the TODOs yourself and test each requirement as you learn it.
The exam brief states that generative AI tools are not allowed during the exam.

## Requirements
- Python 3.10+
- Django 5.x
- Django REST Framework

## Setup (macOS / Linux)
```bash
cd EventHub_Practice_Starter
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Suggested implementation order
1. Complete the custom user model and set `AUTH_USER_MODEL` before the first migration.
2. Define Category, Event, and attendee-related models.
3. Add serializers and validation.
4. Implement list/create and retrieve/update/delete API views.
5. Add optimized ORM queries and test them.
6. Create and run your own Postman requests.
7. Initialize Git and commit your work.

## Checklist
- [ ] Custom email-based user model
- [ ] Category and Event models
- [ ] Organizer relationship
- [ ] Attendee registration relationship
- [ ] Active-event query optimized with `select_related`
- [ ] `Q` lookup: price < 50 OR category slug = `web-dev`
- [ ] `F` lookup: registered attendee count > max capacity
- [ ] DRF serializers and CRUD endpoints
- [ ] Validation and expected HTTP status codes
- [ ] Postman collection exported by you
