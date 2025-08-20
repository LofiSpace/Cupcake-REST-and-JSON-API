from flask import Flask, request, jsonify, render_template
from flask_debugtoolbar import DebugToolbarExtension
from models import db, connect_db, Cupcake

def create_app(test_config=None):
    """Create and configure Flask app."""
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql:///cupcakes_db'
    app.config['SQLALCHEMY_ECHO'] = True
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = "abc123"
    app.config['DEBUG_TB_INTERCEPT_REDIRECTS'] = False

    if test_config:
        app.config.update(test_config)

    connect_db(app)
    DebugToolbarExtension(app)

    def serialize_cupcake(cupcake):
        return {
            "id": cupcake.id,
            "flavor": cupcake.flavor,
            "size": cupcake.size,
            "rating": cupcake.rating,
            "image": cupcake.image
        }

    @app.route("/")
    def show_homepage():
        return render_template("homepage.html")

    @app.route('/api/cupcakes')
    def all_cupcakes():
        cupcakes = Cupcake.query.all()
        serialized = [serialize_cupcake(c) for c in cupcakes]
        return jsonify(cupcakes=serialized)

    @app.route('/api/cupcakes/<int:cupcake_id>')
    def one_cupcake(cupcake_id):
        cupcake = Cupcake.query.get_or_404(cupcake_id)
        return jsonify(cupcake=serialize_cupcake(cupcake))

    @app.route('/api/cupcakes', methods=["POST"])
    def create_cupcake_route():
        data = request.json
        cupcake = Cupcake(
            flavor=data["flavor"],
            size=data["size"],
            rating=data["rating"],
            image=data.get("image")
        )
        db.session.add(cupcake)
        db.session.commit()
        return jsonify(cupcake=serialize_cupcake(cupcake)), 201

    @app.route('/api/cupcakes/<int:cupcake_id>', methods=["PATCH"])
    def update_cupcake(cupcake_id):
        data = request.json
        cupcake = Cupcake.query.get_or_404(cupcake_id)

        if "flavor" in data:
            cupcake.flavor = data["flavor"]
        if "size" in data:
            cupcake.size = data["size"]
        if "rating" in data:
            cupcake.rating = data["rating"]
        if "image" in data:
            cupcake.image = data["image"]

        db.session.commit()
        return jsonify(cupcake=serialize_cupcake(cupcake))

    @app.route('/api/cupcakes/<int:cupcake_id>', methods=["DELETE"])
    def delete_cupcake(cupcake_id):
        cupcake = Cupcake.query.get_or_404(cupcake_id)
        db.session.delete(cupcake)
        db.session.commit()
        return jsonify({"message": "Deleted"})

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)