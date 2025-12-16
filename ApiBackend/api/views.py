from django.http import JsonResponse
from rest_framework import viewsets
from .models import Datos
from .serializador import DatosSerializer
from rest_framework.permissions import IsAuthenticated


def info(request):
    data = {
        "autor": ["Rafael Morales"],
        "asignatura": "Programación Back End",
        "proyecto": "SmartConnect Access Control",
        "descripcion": "API para administrar sensores, usuarios, departamentos y eventos.",
        "version": "1.0"
    }
    return JsonResponse(data)



class DatosViewSet(viewsets.ModelViewSet):
    queryset = Datos.objects.all()
    serializer_class = DatosSerializer
    permission_classes = [IsAuthenticated]
