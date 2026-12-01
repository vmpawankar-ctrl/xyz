# Events API backend

Flask and Supabase API for events and registrations.

## Deploy on Render

This directory is ready to deploy as a Render **Web Service** using `render.yaml`.

1. Push this backend directory to a GitHub repository, or set Render's **Root Directory** to `backend` if the repository contains this folder inside another project.
2. In Render, create a new Blueprint from the repository (or create a Python Web Service with the commands below).
3. Set `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` in the Render service environment. Use the Supabase publishable/anon key; never put a service-role key in this public API.
4. Deploy.

Render commands, if configuring the service manually:

- Build: `pip install -r requirements.txt`
- Start: `gunicorn app:app`

The root directory must contain `app.py`, `requirements.txt`, and `render.yaml`. `.env` and the local virtual environment are excluded by `.gitignore`. Do not upload either one.

## Routes

- `GET /api/events`
- `GET /api/events/<id>`
- `POST /api/registrations` with JSON `{ "user_id": "<uuid>", "event_id": "<uuid>" }`
- `GET /api/me/registrations?user_id=<uuid>`
- `GET /api/events/<id>/registrations`

CORS is configured to allow any origin. These API routes do not use authentication.
