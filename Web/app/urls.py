from django.urls import path
from .views import home,about,login,contact,register
urlpatterns = [
    path("",home),
    path("about/",about),
    path("login/",login),
    path("contact/",contact),
    path("register/",register),
]