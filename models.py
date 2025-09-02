
from .app import db


class Client(db.Model):
    __tablename__ = 'client'
    id = db.Column(db.Integer, nullable=False, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    surname = db.Column(db.String(50), nullable=False)
    credit_card = db.Column(db.String(50))
    car_number = db.Column(db.String(10))

    def __repr__(self):
        return f"Client {self.id}, {self.name}, {self.surname}"

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

class Parking(db.Model):
    __tablename__ = 'parking'
    id = db.Column(db.Integer, nullable=True, primary_key=True)
    address = db.Column(db.String(100), nullable=True)
    opened = db.Column(db.Boolean)
    count_places = db.Column(db.Integer, nullable=True)
    count_available_places = db.Column(db.Integer, nullable=True)
    def __repr__(self):
        return f"Parking {self.id}, {self.address}, {self.count_available_place}"

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}


class Client_parking(db.Model):
    __tablename__ = 'client_parking'
    id = db.Column(db.Integer, nullable=True, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('client.id'))
    parking_id = db.Column(db.Integer, db.ForeignKey('parking.id'))
    time_in = db.Column(db.DateTime)
    time_out = db.Column(db.DateTime)
    client_key = db.relationship('Client', backref='client_parking')
    parking_key = db.relationship('Parking', backref='client_parking')

    def __repr__(self):
        return f"Client parking {self.id}, {self.client_id}, {self.parking_id}"

    def to_json(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}












