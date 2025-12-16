from rest_framework import viewsets, permissions
from .models import Departamento, Sensor, Evento, Barrera, Perfil
from .serializer import *
from .permissions import EsAdminOrReadOnly
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Sensor, Evento



class DepartamentoViewSet(viewsets.ModelViewSet):
    def list(self, request, *args, **kwargs):
        print("USER:", request.user)
        print("HAS PERFIL:", hasattr(request.user, 'perfil'))
        if hasattr(request.user, 'perfil'):
            print("ROL:", request.user.perfil.rol)

        return super().list(request, *args, **kwargs)

    queryset = Departamento.objects.all()
    serializer_class = DepartamentoSerializer
    permission_classes = [IsAuthenticated, EsAdminOrReadOnly]

class SensorViewSet(viewsets.ModelViewSet):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer
    permission_classes = [IsAuthenticated, EsAdminOrReadOnly]

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    permission_classes = [IsAuthenticated, EsAdminOrReadOnly]

class BarreraViewSet(viewsets.ModelViewSet):
    queryset = Barrera.objects.all()
    serializer_class = BarreraSerializer
    permission_classes = [IsAuthenticated, EsAdminOrReadOnly]



from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Sensor, Evento

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def validar_acceso(request):
    uid = request.data.get("uid")

    if not uid:
        return Response(
            {"error": "Debe enviar el campo 'uid'."},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        sensor = Sensor.objects.get(uid=uid)
    except Sensor.DoesNotExist:
        return Response(
            {
                "sensor": uid,
                "acceso": "denegado",
                "detalle": "Sensor no registrado."
            },
            status=status.HTTP_404_NOT_FOUND
        )

    # Determinar acceso según estado
    if sensor.estado == "activo":
        acceso = "permitido"
        status_evento = status.HTTP_200_OK
    else:
        acceso = "denegado"
        status_evento = status.HTTP_403_FORBIDDEN

    # Registrar evento
    Evento.objects.create(sensor=sensor, tipo=acceso)

    return Response(
        {
            "sensor": sensor.uid,
            "estado": sensor.estado,
            "acceso": acceso
        },
        status=status_evento
    )
