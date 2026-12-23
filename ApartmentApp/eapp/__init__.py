from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)
app.secret_key = 'ur)Yh%ATA,[Jv:<>;D_ItzTr,^6?Znrg'
app.config['SQLALCHEMY_DATABASE_URI']= 'mysql+pymysql://root:root@localhost/apartmentdb?charset=utf8mb4'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= True
app.config['PAGE_SIZE']= 6

db = SQLAlchemy(app=app)
login = LoginManager(app=app)

