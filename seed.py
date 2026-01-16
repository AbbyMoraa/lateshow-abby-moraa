from app import app, db
from models import Episode, Guest, Appearance

# Wrap everything in app context
with app.app_context():

    # Optional: clear old data
    db.drop_all()
    db.create_all()

    # -------------------------
    # Create Episodes
    # -------------------------
    episodes = [
        Episode(date="1/11/99", number=1),
        Episode(date="1/12/99", number=2),
        Episode(date="1/13/99", number=3),
        Episode(date="1/14/99", number=4),
        Episode(date="1/15/99", number=5),
    ]

    db.session.add_all(episodes)
    db.session.commit()

    # -------------------------
    # Create Guests
    # -------------------------
    guests = [
        Guest(name="Michael J. Fox", occupation="actor"),
        Guest(name="Sandra Bernhard", occupation="comedian"),
        Guest(name="Tracey Ullman", occupation="television actress"),
        Guest(name="Tom Hanks", occupation="actor"),
        Guest(name="Oprah Winfrey", occupation="television host"),
    ]

    db.session.add_all(guests)
    db.session.commit()

    # -------------------------
    # Create Appearances
    # -------------------------
    appearances = [
        Appearance(episode_id=episodes[0].id, guest_id=guests[0].id, rating=4),
        Appearance(episode_id=episodes[0].id, guest_id=guests[1].id, rating=5),
        Appearance(episode_id=episodes[1].id, guest_id=guests[2].id, rating=3),
        Appearance(episode_id=episodes[2].id, guest_id=guests[3].id, rating=5),
        Appearance(episode_id=episodes[3].id, guest_id=guests[4].id, rating=4),
        Appearance(episode_id=episodes[4].id, guest_id=guests[0].id, rating=2),
    ]

    db.session.add_all(appearances)
    db.session.commit()

    print("Database seeded successfully!")
