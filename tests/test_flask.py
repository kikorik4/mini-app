from datetime import datetime

import pytest

from module_29_testing.hw.tests.factories import ParkingFactory, ClientFactory


def test_user(client) -> None:
    resp = client.get("/client/1")
    assert resp.status_code == 200
    assert resp.json == {"id": 1, "name": "name", "surname": "surname",
                         "credit_card": "credit_card", "car_number":"bip-bip"}


def test_create_client(client) -> None:
    client_data = {"name": "Никита", "surname": "Нестеренко",
                 "credit_card": "credit_card"}
    resp = client.post("/clients", data=client_data)
    assert resp.status_code == 201


def test_create_parking(client) -> None:
    parking_data = {"address": "ул. Волхонка", "count_places": 15,
                 "count_available_places": 10}
    resp = client.post("/parking", data=parking_data)
    assert resp.status_code == 201

def test_app_config(app):
    assert not app.config['DEBUG']
    assert app.config['TESTING']
    assert app.config['SQLALCHEMY_DATABASE_URI'] == "sqlite://"


@pytest.mark.parametrize("route", ["/clients/1",
                                   "/clients"])
def test_route_status(client, route):
    rv = client.get(route)
    assert rv.status_code == 200

@pytest.mark.parking
def test_come_in_parking(client):
    client_parking_data = {"client_id": 1, "parking_id": 1,
                           "time_in": datetime.now()}
    resp = client.post("/come_in_parking", data=client_parking_data)
    assert resp.status_code == 201


@pytest.mark.parking
def test_come_out_parking(client):
    pass


def test_client_creation(client):
    client = ClientFactory.create()
    assert client.name is not None
    assert client.surname is not None
    assert client.car_number is not None
    assert isinstance(client.credit_card, bool)

def test_parking_creation():
    parking = ParkingFactory.create()
    assert parking.address is not None
    assert isinstance(parking.opened, bool)
    assert isinstance(parking.count_places, int)
    assert isinstance(parking.count_available_places, int)
    assert parking.count_available_places <= parking.count_places