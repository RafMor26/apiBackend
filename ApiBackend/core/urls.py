
from django.urls import path
from rest_framework import routers
from .views import (
    DepartamentoViewSet,
    SensorViewSet,
    EventoViewSet,
    BarreraViewSet,
    validar_acceso
)

router = routers.DefaultRouter()
router.register(r"departamentos", DepartamentoViewSet)
router.register(r"sensores", SensorViewSet)
router.register(r"eventos", EventoViewSet)
router.register(r"barrera", BarreraViewSet)

urlpatterns = [
    path("validar-acceso/", validar_acceso),
]

urlpatterns += router.urls
