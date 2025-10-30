from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path("thanks/", views.success, name="thanks"),
    path("error/", views.fail, name="error")
]