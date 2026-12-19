from sqlalchemy.orm import relationship

from eapp import db, app
from sqlalchemy import Column, Integer, String, Float, Text, Boolean, ForeignKey, Double
from sqlalchemy.orm import relationship


class BaseModel(db.Model):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)

class Type(BaseModel):
    name = Column(String(50), nullable=False)
    apartments = relationship('Apartment', backref='type', lazy=True)
    def __str__(self):
        return self.name

class Apartment(BaseModel):
    name = Column(String(50), nullable=False)
    description = Column(Text)
    image = Column(String(200))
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

        rooms = [{
            'name': 'A101',
            'description': '730 Lạc Long Quân, Tân Bình',
            'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797653035/933252651_4764732417127949_3695200110022540331_n.jpg',
            'price': 3390000,
            'acreage': 20,
            'type_id': 1
        }, {
            'name': 'STU101',
            'description': '839 Lê Văn Lương, Phước Kiển',
            'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797653395/939709595_2151502942136534_383608106750202709_n.jpg',
            'price': 4000000,
            'acreage': 40,
            'type_id': 4
        }, {
            'name': 'A102',
            'description': '907 Đường Lê Văn Lương, Nhà Bè',
            'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797653720/937461775_1191071563432386_4529091347253003814_n.jpg',
            'price': 3500000,
            'acreage': 35,
            'type_id': 1
        }, {
            'name': 'B101',
            'description': '111 Nguyễn Xí',
            'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797653720/937461775_1191071563432386_4529091347253003814_n.jpg',
            'price': 9000000,
            'acreage': 35,
            'type_id': 2
        }, {
            'name': 'DU101',
            'description': '282 Trần Hưng Đạo',
            'image': 'https://res.cloudinary.com/wlpnkbtg/image/upload/v1797697474/933598469_1702842988151597_6814286059456785186_n.jpg',
            'price': 1000000,
            'acreage': 65,
            'type_id': 3
        }]

        for r in rooms:
            a = Apartment(name=r['name'], description=r['description'], image=r['image'], price=r['price'], acreage=r['acreage'], type_id=r['type_id'])
            db.session.add(a)

        db.session.commit()