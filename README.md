# Damm Smart Truck System

A logistics optimisation prototype built for INTERHACK BCN 2026. The Django application brings delivery routing and truck loading into one operational workflow, helping a dispatcher explore stop order, travel estimates, loading zones and returnable packaging.

## Capabilities

- Optimises delivery stop sequences with OR-Tools, with a heuristic fallback.
- Requests road travel-time estimates from OSRM and falls back to Haversine-based estimates when unavailable.
- Presents routes, stops and delivery summaries in a Leaflet map and operational dashboard.
- Organises products across truck zones P1–P6, including a zone reserved for returnable packaging.
- Provides a Gemini-backed assistant for questions about the route and load plan when an API key is configured.
- Reads operational records from MongoDB through Django's configured database connection.

## Architecture

```text
Django views and JSON endpoints
  ├── route planning: OR-Tools, OSRM, Haversine fallback
  ├── load planning: truck zones and returnable packaging
  ├── MongoDB: delivery, address, schedule and product collections
  └── Gemini API: optional operational assistant
             ↓
Templates, JavaScript, Leaflet and Bootstrap
```

`damm/mapa.py` contains routing and travel-time logic; `damm/views.py` assembles dashboard, route, load-plan and assistant responses. The interface is an MVP for exploring operational decisions, not a dispatch system.

## Stack

Python, Django, django-mongodb-backend, MongoDB, OR-Tools, Pandas, Leaflet, Bootstrap, OpenStreetMap/OSRM and the optional Gemini API.

## Setup

Use Python 3 and a MongoDB instance containing the collections expected by `damm/views.py` and `damm/mapa.py`. Create a local `.env` file (ignored by Git) with:

```env
SECRET_KEY=<generate-a-unique-secret>
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
MONGODB_URI=mongodb://127.0.0.1:27017
MONGODB_NAME=BD_DAMM
GEMINI_API_KEY=
GEMINI_MODEL=gemini-2.5-flash
ROUTE_DEMO_LIMIT=5
```

Generate a secret with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`. The application refuses to start without `SECRET_KEY`; with `DEBUG=False`, it also requires at least 32 characters. For a hosted deployment, set `DEBUG=False`, configure the real host names, and use managed secret storage. Django views and route generation use the same `MONGODB_URI` and `MONGODB_NAME` settings; the map helper no longer reads a separate URI or hard-codes a database name.

Install and run locally:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py check
python manage.py runserver
```

Open `/dashboard`, `/mapa` or `/distribucion`. The route and dashboard views require a reachable MongoDB populated with the expected collections. The chat endpoint is available only when `GEMINI_API_KEY` is configured. Do not use production credentials or operational databases for local evaluation.

## Data and privacy

This repository currently contains challenge-provided operational CSV and JSON files. Their schemas include customer names, street addresses, postcodes, delivery identifiers, schedules, product details and transport information. Redistribution permission is unclear. **Do not promote this repository publicly until the data owner confirms permission and the checked-in files receive manual privacy remediation.** See [DATA_PRIVACY_REVIEW.md](DATA_PRIVACY_REVIEW.md) for the affected paths and field categories. The files are retained unchanged; this README does not reproduce any records.

## Scope and limitations

This is a hackathon MVP. OSRM and Nominatim depend on public services and may rate-limit requests. The route demo limits the number of stops, and the dashboard's impact figures support exploration rather than audited operational reporting. No automated test suite currently covers database-backed flows.

## Team and attribution

Created as a five-person hackathon project by Carlos Morales Artés, François Liraud Mathieu, Ghazal Khitou Khitou, Silvia Monfort Moya and Erik Andres Villca Tunari. The repository does not establish module-level ownership.

## License

No license is included. All rights are reserved unless the repository owner adds a license.
