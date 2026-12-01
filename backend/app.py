import os
from uuid import UUID

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from postgrest import APIError
from supabase import Client, create_client

load_dotenv()

app = Flask(__name__)

supabase_url = os.environ.get("SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_PUBLISHABLE_KEY") or os.environ.get("SUPABASE_ANON_KEY")
if not supabase_url or not supabase_key:
    raise RuntimeError("Set SUPABASE_URL and SUPABASE_PUBLISHABLE_KEY (or SUPABASE_ANON_KEY).")
supabase: Client = create_client(supabase_url, supabase_key)


@app.after_request
def add_cors_headers(response):
    # Public API: any web origin may make requests. Credentials are intentionally disabled.
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    response.headers["Vary"] = "Origin"
    return response


@app.route("/", methods=["GET"])
def index():
    return jsonify({"service": "events-api", "endpoints": [
        "GET /api/events", "GET /api/events/<id>", "POST /api/registrations",
        "GET /api/me/registrations?user_id=<uuid>",
        "GET /api/events/<id>/registrations",
    ]})


def valid_uuid(value):
    try:
        return str(UUID(str(value)))
    except (ValueError, TypeError, AttributeError):
        return None


def db_error(error):
    # Avoid returning database internals or credentials to unauthenticated callers.
    app.logger.exception("Supabase request failed: %s", error)
    return jsonify({"error": "Database request failed."}), 500


@app.route("/api/events", methods=["GET"])
def list_events():
    try:
        response = supabase.table("events").select("*").execute()
        return jsonify(response.data)
    except APIError as error:
        return db_error(error)


@app.route("/api/events/<event_id>", methods=["GET"])
def get_event(event_id):
    event_id = valid_uuid(event_id)
    if not event_id:
        return jsonify({"error": "event id must be a UUID."}), 400
    try:
        response = supabase.table("events").select("*").eq("id", event_id).limit(1).execute()
        if not response.data:
            return jsonify({"error": "Event not found."}), 404
        return jsonify(response.data[0])
    except APIError as error:
        return db_error(error)


@app.route("/api/registrations", methods=["POST"])
def create_registration():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400
    user_id = valid_uuid(payload.get("user_id"))
    event_id = valid_uuid(payload.get("event_id"))
    if not user_id or not event_id:
        return jsonify({"error": "user_id and event_id must both be valid UUIDs."}), 400

    try:
        event_response = supabase.table("events").select("id,capacity,status").eq("id", event_id).limit(1).execute()
        if not event_response.data:
            return jsonify({"error": "Event not found."}), 404
        event = event_response.data[0]
        if event.get("status") and str(event["status"]).lower() not in ("open", "active", "published"):
            return jsonify({"error": "Event is not accepting registrations."}), 409

        existing = supabase.table("registrations").select("id").eq("user_id", user_id).eq("event_id", event_id).limit(1).execute()
        if existing.data:
            return jsonify({"error": "User is already registered for this event."}), 409

        if event.get("capacity") is not None:
            count = supabase.table("registrations").select("id", count="exact").eq("event_id", event_id).execute()
            if count.count is not None and count.count >= event["capacity"]:
                return jsonify({"error": "Event has reached capacity."}), 409

        created = supabase.table("registrations").insert({"user_id": user_id, "event_id": event_id}).execute()
        return jsonify(created.data[0]), 201
    except APIError as error:
        # Unique constraint protects against concurrent duplicate registrations.
        if getattr(error, "code", None) == "23505":
            return jsonify({"error": "User is already registered for this event."}), 409
        return db_error(error)


@app.route("/api/me/registrations", methods=["GET"])
def my_registrations():
    # Authentication is intentionally disabled. Clients identify the user via query string.
    user_id = valid_uuid(request.args.get("user_id"))
    if not user_id:
        return jsonify({"error": "Provide a valid user_id UUID query parameter."}), 400
    try:
        response = supabase.table("registrations").select("*").eq("user_id", user_id).order("created_at", desc=True).execute()
        return jsonify(response.data)
    except APIError as error:
        return db_error(error)


@app.route("/api/events/<event_id>/registrations", methods=["GET"])
def event_registrations(event_id):
    event_id = valid_uuid(event_id)
    if not event_id:
        return jsonify({"error": "event id must be a UUID."}), 400
    try:
        event = supabase.table("events").select("id").eq("id", event_id).limit(1).execute()
        if not event.data:
            return jsonify({"error": "Event not found."}), 404
        registrations = supabase.table("registrations").select("id,user_id,event_id,created_at").eq("event_id", event_id).order("created_at").execute()
        rows = registrations.data
        user_ids = list({row["user_id"] for row in rows if row.get("user_id")})
        users_by_id = {}
        if user_ids:
            users = supabase.table("users").select("id,email,role").in_("id", user_ids).execute()
            users_by_id = {user["id"]: user for user in users.data}
        for row in rows:
            row["user"] = users_by_id.get(row.get("user_id"))
        return jsonify(rows)
    except APIError as error:
        return db_error(error)


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG", "false").lower() == "true")
