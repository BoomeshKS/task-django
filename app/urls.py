from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('user/add', views.add_user, name="user_add"),
    path('user/get', views.get_user, name="user_add"),
    path('user/edit/<int:id>', views.edit_user, name="user_add"),
    path('user/delete/<int:id>', views.delete_user, name="user_add"),
]
