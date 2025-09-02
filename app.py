from datetime import datetime
from typing import List

from flask_sqlalchemy import SQLAlchemy
from flask import Flask, jsonify, request

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///parking.db'
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)

    from .models import Client, Parking, Client_parking

    with app.app_context():
        db.create_all()

    @app.route('/clients', methods=['GET'])
    def get_client():
        """Получение клиентов"""
        clients: List[Client] = db.session.query(Client).all()
        clients_list = [c.to_json() for c in clients]
        return jsonify(clients_list), 200

    @app.route("/clients/<int:id>", methods=['GET'])
    def get_user_handler(id: int):
        """Получение клиента по ид"""
        client: Client = db.session.query(Client).get(id)
        return jsonify(client.to_json()), 200

    @app.route("/clients", methods=['POST'])
    def create_user_handler():
        """Создание нового клиента"""
        name = request.form.get('name', type=str)
        credit_card = request.form.get('credit_card', type=str)
        surname = request.form.get('surname', type=str)

        new_client= Client(name=name,
                        surname=surname,
                        credit_card=credit_card)

        db.session.add(new_client)
        db.session.commit()
        return '', 201

    @app.route("/parking", methods=['POST'])
    def create_parking():
        """Создание новой парковки"""
        address = request.form.get('address', type=str)
        count_places = request.form.get('count_places', type=int)
        count_available_places = request.form.get('count_available_places', type=int)

        new_product = Parking(address=address,
                              count_places=count_places,
                              count_available_places=count_available_places)

        db.session.add(new_product)
        db.session.commit()
        return '', 201

    @app.route("/come_in_parking", methods=['POST'])
    def come_in_parking():
        """Регистрация клиента, заезжающего на парковку"""
        client_id = request.form.get('client_id', type=int)
        parking_id = request.form.get('parking_id', type=int)
        time_in = datetime.now()
        parking = db.session.query(Parking).get(parking_id)
        if parking.opened:
            parking.count_available_places -= 1
        else:
            return {'message': 'No parking place'}, 404

        new_client_parking = Client_parking(client_id=client_id,
                              parking_id=parking_id,
                              time_in=time_in)

        db.session.add(new_client_parking)
        db.session.commit()
        return '', 201

    @app.route("/come_out_parking", methods=['DELETE'])
    def create_product_handler():
        """Регистрация клиента, уезжающего с парковки"""
        client_id = request.form.get('client_id', type=int)
        parking_id = request.form.get('parking_id', type=int)
        time_out = datetime.now()
        client_parking = db.session.query(Client_parking).get(client_id)
        parking = db.session.query(Parking).get(parking_id)
        if client_parking:
            client_parking.time_out = time_out
            parking.count_available_places += 1
            db.session.commit()
            return '', 204
        else:
            return {'message': 'Not found'}, 404

    return app









