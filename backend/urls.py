from django.urls import path

from backend import views

urlpatterns = [
    path("get/resolution", views.get_resolution),
    path("convert/grayscale", views.convert_grayscale),
]
