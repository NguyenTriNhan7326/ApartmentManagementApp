import hashlib

from eapp import db, app
from eapp.models import Type, Apartment, User


def load_type():
    return Type.query.order_by('id').all()

def load_apartment(kw=None, type_id=None, page=1):
    query = Apartment.query

    if kw:
        query = query.filter(Apartment.description.contains(kw))

    if type_id:
        query = query.filter(Apartment.type_id == type_id)

    page_size = app.config['PAGE_SIZE']
    start = (page - 1) * page_size

    return query.order_by('id').slice(start, start + page_size).all()


def apartment_count():
    return Apartment.query.count()

def authenticate(username, password):
    password = str(hashlib.md5(password.strip().encode('utf-8')).hexdigest())

    return User.query.filter(User.username.__eq__(username), User.password.__eq__(password)).first()

def get_user_by_id(id):
    return User.query.get(id)