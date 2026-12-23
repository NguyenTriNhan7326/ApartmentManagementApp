import hashlib

from sqlalchemy.orm import relationship

from eapp import db, app
from sqlalchemy import Column, Integer, String, Float, Text, Boolean, ForeignKey, Double, Enum
from sqlalchemy.orm import relationship
from flask_login import UserMixin
from enum import Enum as RoleEnum


class BaseModel(db.Model):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)

class UserRoleEnum(RoleEnum):
    USER = 1
    LANDLORD = 2
    ADMIN = 3

class User(BaseModel, UserMixin):
    name = Column(String(50), nullable=False)
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(50), nullable=False)
    password = Column(String(50), nullable=False)
    avatar = Column(String(100), default='https://res.cloudinary.com/wlpnkbtg/image/upload/v1797914215/default-icon.webp')
    user_role = Column(Enum(UserRoleEnum), default=UserRoleEnum.USER)

class Type(BaseModel):
    name = Column(String(50), nullable=False)
    apartments = relationship('Apartment', backref='type', lazy=True)
    def __str__(self):
        return self.name

class Apartment(BaseModel):
    name = Column(String(50), nullable=False)
    description = Column(Text)
    image = Column(String(100))
    active = Column(Boolean, default=True)
    price = Column(Float, default=0)
    acreage = Column(Double, default=0)
    type_id = Column(Integer, ForeignKey(Type.id), nullable=False)

    def __str__(self):
        return self.name

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

        # t1 = Type(name='1PN')
        # t2 = Type(name='2PN')
        # t3 = Type(name='Duplex')
        # t4 = Type(name='Studio')
        #
        # db.session.add_all([t1, t2, t3, t4])
        # 
        # rooms = [{
        #     'name': 'A101',
        #     'description': '730 Lạc Long Quân, Tân Bình',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797699969/1PN_1.jpg',
        #     'price': 3390000,
        #     'acreage': 20,
        #     'type_id': 1
        # }, {
        #     'name': 'STU101',
        #     'description': '839 Lê Văn Lương, Phước Kiển',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700006/Studio.jpg',
        #     'price': 4000000,
        #     'acreage': 40,
        #     'type_id': 4
        # }, {
        #     'name': 'A102',
        #     'description': '907 Đường Lê Văn Lương, Nhà Bè',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700006/1PN_2.jpg',
        #     'price': 3500000,
        #     'acreage': 35,
        #     'type_id': 1
        # }, {
        #     'name': 'B101',
        #     'description': '111 Nguyễn Xí',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700006/2PN.jpg',
        #     'price': 9000000,
        #     'acreage': 35,
        #     'type_id': 2
        # }, {
        #     'name': 'DU101',
        #     'description': '282 Trần Hưng Đạo',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700157/Duplex.jpg',
        #     'price': 1000000,
        #     'acreage': 65,
        #     'type_id': 3
        # }, {
        #     'name': 'A101',
        #     'description': '730 Lạc Long Quân, Tân Bình',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797699969/1PN_1.jpg',
        #     'price': 3390000,
        #     'acreage': 20,
        #     'type_id': 1
        # }, {
        #     'name': 'STU101',
        #     'description': '839 Lê Văn Lương, Phước Kiển',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700006/Studio.jpg',
        #     'price': 4000000,
        #     'acreage': 40,
        #     'type_id': 4
        # }, {
        #     'name': 'A102',
        #     'description': '907 Đường Lê Văn Lương, Nhà Bè',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700006/1PN_2.jpg',
        #     'price': 3500000,
        #     'acreage': 35,
        #     'type_id': 1
        # }, {
        #     'name': 'B101',
        #     'description': '111 Nguyễn Xí',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700006/2PN.jpg',
        #     'price': 9000000,
        #     'acreage': 35,
        #     'type_id': 2
        # }, {
        #     'name': 'DU101',
        #     'description': '282 Trần Hưng Đạo',
        #     'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797700157/Duplex.jpg',
        #     'price': 1000000,
        #     'acreage': 65,
        #     'type_id': 3
        # }]
        #
        # for r in rooms:
        #     a = Apartment(name=r['name'], description=r['description'], image=r['image'], price=r['price'], acreage=r['acreage'], type_id=r['type_id'])
        #     db.session.add(a)
        #
        # user = User(name="Nguyễn Văn A", username="A", email='comicreader113@gmail.com',
        #             password=str(hashlib.md5('123456'.encode('utf-8')).hexdigest()),
        #             avatar='https://res.cloudinary.com/wlpnkbtg/image/upload/v1796397661/xl0pi9qmaxrrtvy5s5zl.png',
        #             user_role=UserRoleEnum.ADMIN)
        #
        # db.session.add(user)

        db.session.commit()