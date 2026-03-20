Content Monitoring & Flagging System

Overview

This project is a backend system built using Django and Django REST Framework that monitors content based on user-defined keywords, generates match flags, and supports a review workflow with suppression logic.

Features

Add keywords via API
Scan content from a mock dataset
Keyword-based scoring system
Flag generation
Review workflow (pending, relevant, irrelevant)
Suppression logic for irrelevant content

Tech Stack

Python
Django
Django REST Framework
SQLite

Setup Instructions

bash
git clone <your-repo-url>
cd monitor
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

API Endpoints

Create Keyword

POST /api/keywords/

json
{
"name": "django"
}

Trigger Scan

POST /api/scan/

List Flags

GET /api/flags/

Optional filter:
GET /api/flags/?status=pending

Update Flag

PATCH /api/flags/{id}/

```json
{
  "status": "irrelevant"
}
```

Matching Logic

Exact match in title → score = 100
Partial match in title → score = 70
Match in body → score = 40

Suppression Logic

If a flag is marked **irrelevant**, it will not appear again in future scans unless the content item is updated.

This is handled by comparing:

- `content_item.last_updated`
- `flag.last_reviewed_at`

Assumptions

- Matching is case-insensitive
- Content uniqueness based on title
- Mock dataset used instead of external API
- One flag per keyword-content pair

Project Structure

- models → database schema
- serializers → API layer
- views → endpoints
- services → business logic
