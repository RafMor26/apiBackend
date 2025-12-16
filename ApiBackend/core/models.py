from django.db import models
from django.contrib.auth.models import User

class Departamento(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre



class Sensor(models.Model):
    ESTADOS = [
        ("activo", "Activo"),
        ("inactivo", "Inactivo"),
        ("bloqueado", "Bloqueado"),
        ("perdido", "Perdido"),
    ]

    uid = models.CharField(max_length=100, unique=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="activo")
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.uid} ({self.estado})"

class Evento(models.Model):
    ACCESO = [
        ("permitido", "Permitido"),
        ("denegado", "Denegado"),
    ]

    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE)
    fecha = models.DateTimeField(auto_now_add=True)
    tipo = models.CharField(max_length=20, choices=ACCESO)

    def __str__(self):
        return f"{self.sensor.uid} - {self.tipo}"


class Barrera(models.Model):
    ESTADOS = [
        ("abierta", "Abierta"),
        ("cerrada", "Cerrada"),
    ]

    estado = models.CharField(max_length=10, choices=ESTADOS, default="cerrada")

    def __str__(self):
        return f"Barrera: {self.estado}"



class Perfil(models.Model):
    ROLES = [
        ("admin", "Admin"),
        ("operador", "Operador"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rol = models.CharField(max_length=20, choices=ROLES)

    def __str__(self):
        return f"{self.user.username} - {self.rol}"
