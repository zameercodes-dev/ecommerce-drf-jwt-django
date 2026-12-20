from django.urls import path
from .views import loginApiview,registerview
urlpatterns = [
    path("login/", loginApiview.as_view(), name="login"),
    path('register/',registerview.as_view(),name='register')
]