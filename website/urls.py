from django.urls import path

from website.views import HomeView,tarifaView

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("tarifa/", tarifaView.as_view(), name="tarifa"),
]