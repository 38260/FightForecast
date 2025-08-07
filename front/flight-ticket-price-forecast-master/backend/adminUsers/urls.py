# tasks/urls.py
from django.urls import path, re_path
from . import views

app_name = 'adminUsers'

urlpatterns = [
    path("add", views.add_personal, name='add_personal'),
    path("data", views.get_personal, name='get_personal'),
    path("save", views.save_personal, name='save_personal'),
    path("delete", views.delete_personal, name='delete_personal'),
    path("model/new", views.update_data, name='update_data'),
    path("manageFlight/save", views.save_manageFlight, name='save_manegeFlight'),
    path("manageFlight/add",views.add_manageFlight, name='add_manegeFlight'),
    path("manageFlight/data", views.data_manageFlight, name='get_manegeFlight'),
    path("manageFlight/delete", views.delete_manageFlight, name='delete_manegeFlight')
]
