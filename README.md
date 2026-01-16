## Late Show — Guest Appearances API 🎤
A small Flask application that models late-night show episodes, guests, and their appearance ratings. It exposes a simple JSON API to list episodes and guests, create and delete appearances, and view nested relationships between episodes, appearances, and guests.

## Tech Stack 🔧
Python 3
Flask
Flask-SQLAlchemy
Flask-Migrate (Alembic)
SQLite (default)

## Setup & Installation 
Clone the repo:

git clone cd lateshow-ahmed-ali

Create and activate a virtual environment:

python -m venv venv source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Ensure the instance/ directory exists (the SQLite DB will be created there):

mkdir -p instance

Seed the database with example data (optional — see notes below):

python seed.py

Run the app:

python app.py

or using Flask CLI:

export FLASK_APP=app.py flask run

The API will be available at http://127.0.0.1:5000 by default.

## Database & Seeding 🌱
The application uses SQLite and stores the DB at instance/app.db by default (configured in config.py).
The seed.py script will:
drop and recreate all tables, then
load sample data from data/appearances.csv.
Warning: seed.py calls db.drop_all() and will erase existing data — use with caution.

## API Endpoints 📡
GET /episodes

Returns a list of episodes (id, date, number).
GET /episodes/

Returns episode detail with nested appearances and nested guest objects.
GET /guests

Returns a list of guests (id, name, occupation).
POST /appearances

Creates an appearance.
JSON body: { "rating": <1-5>, "episode_id": <int>, "guest_id": <int> }
Returns 201 with the created appearance and nested episode & guest info.
Validation errors return 400.
DELETE /appearances/

Deletes the appearance with the given id. Returns 200 on success or 404 if not found.

## Examples 
List episodes:

curl http://127.0.0.1:5000/episodes

Get a single episode:

curl http://127.0.0.1:5000/episodes/1

Create an appearance:

curl -X POST -H "Content-Type: application/json"
-d '{"rating": 5, "episode_id": 1, "guest_id": 1}'
http://127.0.0.1:5000/appearances

Delete an appearance:

curl -X DELETE http://127.0.0.1:5000/appearances/1

