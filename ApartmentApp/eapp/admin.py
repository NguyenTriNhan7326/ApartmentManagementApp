from flask import redirect
from flask_admin import Admin, expose, AdminIndexView, BaseView
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user, logout_user
from wtforms.fields.numeric import FloatField

from eapp import app, db
from eapp.models import UserRoleEnum, Apartment, User, Type


class MyAdminIndexView(AdminIndexView):
    @expose('/')
    def index(self):
        return self.render('admin/index.html')

admin = Admin(app=app, name='AptManage Admin', index_view = MyAdminIndexView())

class AdminModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated and current_user.user_role == UserRoleEnum.ADMIN

class AuthenticateView(BaseView):
    def is_accessible(self):
        return current_user.is_authenticated

class ApartmentView(AdminModelView):
    column_list= ['id', 'name', 'acreage', 'type', 'active']
    column_searchable_list = ['name', 'acreage']
    can_export = True
    exit_modal = True
    column_editable_list = ['name']
    column_filters = ['name']

class LogoutView(AuthenticateView):
    @expose('/')
    def index(self):
        logout_user()
        return redirect('/admin')


admin.add_view(AdminModelView(Type, db.session))
admin.add_view(ApartmentView(Apartment, db.session))
admin.add_view(AdminModelView(User, db.session))
admin.add_view(LogoutView(name="Đăng xuất"))