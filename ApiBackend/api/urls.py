from django.urls import path, include
from rest_framework import routers
from .views import info, DatosViewSet

router = routers.DefaultRouter()
router.register(r"datos", DatosViewSet, basename="datos")

urlpatterns = [
    path("info/", info),
    path("", include(router.urls)),
]
