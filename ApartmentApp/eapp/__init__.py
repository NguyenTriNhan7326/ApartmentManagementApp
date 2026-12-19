from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app_secret_key = 'ur)Yh%ATA,[Jv:<>;D_ItzTr,^6?Znrg'
app.config['SQLALCHEMY_DATABASE_URI']= 'mysql+pymysql://root:root@localhost/apartmentdb?charset=utf8mb4'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']= True
db = SQLAlchemy(app=app)

