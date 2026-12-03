from django.urls import path
from . import views

app_name = "shop"

urlpatterns = [
    path("", views.catalog_view, name="catalog"),
]