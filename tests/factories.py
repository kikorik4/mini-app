import factory
from factory import fuzzy
from faker.proxy import Faker

from module_29_testing.hw.app import db
from module_29_testing.hw.models import Client, Parking, Client_parking

faker = Faker()

class ClientFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Client
        sqlalchemy_session = db.session
    class Params:
        chans = factory.Faker('boolean', chance_of_getting_true=50)

    name = factory.Faker('first_name')
    surname = factory.Faker('last_name')
    credit_card = factory.Maybe('chans', yes_declaration=factory.Faker('credit_card_factory'),
                                no_declaration=None)
    car_number = fuzzy.FuzzyText(length=8, chars='1234567890ABEKMHOPCTYX')


class ParkingFactory(factory.alchemy.SQLAlchemyModelFactory):
    class Meta:
        model = Parking
        sqlalchemy_session = db.session

    address = factory.Faker('address')
    opened = factory.Faker('boolean')
    count_places = factory.Faker('random_int', min=10, max=100)
    @factory.lazy_attribute
    def count_available_places(self):
        return faker.random_int(min=0, max=self.count_places)


