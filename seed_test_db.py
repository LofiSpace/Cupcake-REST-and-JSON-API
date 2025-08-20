"""Seed the test database for cupcakes."""

from app import app
from models import db, Cupcake

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql:///cupcakes_test'
app.config['SQLALCHEMY_ECHO'] = False

with app.app_context():
    
    db.drop_all()
    db.create_all()

    cupcakes = [
        Cupcake(
            flavor="Chocolate",
            size="Medium",
            rating=9,
            image="https://tinyurl.com/chocolate-cupcake"
        ),
        Cupcake(
            flavor="Vanilla",
            size="Large",
            rating=8,
            image="https://tinyurl.com/vanilla-cupcake"
        ),
        Cupcake(
            flavor="Strawberry",
            size="Small",
            rating=7,
            image="https://tinyurl.com/strawberry-cupcake"
        )
    ]

    db.session.add_all(cupcakes)
    db.session.commit()

    print("Test database seeded successfully!")