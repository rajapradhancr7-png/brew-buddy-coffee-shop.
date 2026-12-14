from django.urls import path
from . import views

app_name = "cafe"

urlpatterns = [
    path("", views.home, name="home"),
    path("menu/", views.menu, name="menu"),
    path("manage/", views.manage_menu, name="manage_menu"),
    path("manage/add/", views.add_menu_item, name="add_menu_item"),
    path("manage/<int:pk>/edit/", views.edit_menu_item, name="edit_menu_item"),
    path("manage/<int:pk>/delete/", views.delete_menu_item, name="delete_menu_item"),
]
