from unittest import TestCase
from app import create_app
from models import db, Cupcake

TEST_CONFIG = {
    'SQLALCHEMY_DATABASE_URI': 'postgresql:///cupcakes_test',
    'SQLALCHEMY_ECHO': False,
    'TESTING': True
}

app = create_app(TEST_CONFIG)

with app.app_context():
    db.drop_all()
    db.create_all()

CUPCAKE_DATA = {
    "flavor": "TestFlavor",
    "size": "TestSize",
    "rating": 5,
    "image": "http://test.com/cupcake.jpg"
}

CUPCAKE_DATA_2 = {
    "flavor": "TestFlavor2",
    "size": "TestSize2",
    "rating": 10,
    "image": "http://test.com/cupcake2.jpg"
}


class CupcakeViewsTestCase(TestCase):
    """Tests for cupcake API routes."""

    def setUp(self):
        self.ctx = app.app_context()
        self.ctx.push()

        Cupcake.query.delete()
        db.session.commit()

        cupcake = Cupcake(**CUPCAKE_DATA)
        db.session.add(cupcake)
        db.session.commit()
        self.cupcake = cupcake

    def tearDown(self):
        db.session.rollback()
        self.ctx.pop()

    def test_list_cupcakes(self):
        with app.test_client() as client:
            resp = client.get("/api/cupcakes")
            self.assertEqual(resp.status_code, 200)
            data = resp.json
            self.assertEqual(len(data["cupcakes"]), 1)
            self.assertEqual(data["cupcakes"][0]["flavor"], "TestFlavor")

    def test_get_cupcake(self):
        with app.test_client() as client:
            url = f"/api/cupcakes/{self.cupcake.id}"
            resp = client.get(url)
            self.assertEqual(resp.status_code, 200)
            data = resp.json
            self.assertEqual(data["cupcake"]["flavor"], "TestFlavor")

    def test_create_cupcake(self):
        with app.test_client() as client:
            resp = client.post("/api/cupcakes", json=CUPCAKE_DATA_2)
            self.assertEqual(resp.status_code, 201)
            data = resp.json
            self.assertEqual(data["cupcake"]["flavor"], "TestFlavor2")
            self.assertEqual(Cupcake.query.count(), 2)

    def test_update_cupcake(self):
        with app.test_client() as client:
            update_data = {"flavor": "UpdatedFlavor", "rating": 10}

            url = f"/api/cupcakes/{self.cupcake.id}"
            resp = client.patch(url, json=update_data)
            self.assertEqual(resp.status_code, 200)

            data = resp.json
            self.assertEqual(data['cupcake']['flavor'], "UpdatedFlavor")
            self.assertEqual(data['cupcake']['rating'], 10)

            updated = Cupcake.query.get(self.cupcake.id)
            self.assertEqual(updated.flavor, "UpdatedFlavor")
            self.assertEqual(updated.rating, 10)

    def test_delete_cupcake(self):
        with app.test_client() as client:
            url =  f"/api/cupcakes/{self.cupcake.id}"
            resp = client.delete(url)

            self.assertEqual(resp.status_code, 200)

            data = resp.get_json()
            self.assertEqual(data, {"message": "Deleted"})

            deleted = Cupcake.query.get(self.cupcake.id)
            self.assertIsNone(deleted)