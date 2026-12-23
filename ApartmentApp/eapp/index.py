import math

from flask import render_template, request, redirect
from flask_login import login_user
from eapp import app, dao, login
from eapp.models import Apartment


@app.route('/')
def index():
    apartments = dao.load_apartment(kw= request.args.get('kw'),
                                    type_id= request.args.get('type_id'),
                                    page=int(request.args.get('page', 1)))
    page_size = app.config['PAGE_SIZE']

    return render_template('index.html', apartments=apartments, page=math.ceil(dao.apartment_count()/page_size))

@app.context_processor
def context_processor():
    return {
        'types': dao.load_type()
    }

@app.route('/login')
def login_view():
    return render_template('login.html')

@app.route('/login', methods=['post'])
def login_process():
    username = request.form['username']
    password = request.form['password']
    u = dao.authenticate(username, password)

    err_msg = None
    if u:
        login_user(user=u)

    next = request.args.get('next')
    if next:
        return redirect(next)
    return redirect('/admin')

@app.route('/register')
def register_view():
    return render_template('register.html')

@login.user_loader
def load_user(user_id):
    return dao.get_user_by_id(user_id)

if __name__=='__main__':
    from eapp import admin
    app.run(debug=True)