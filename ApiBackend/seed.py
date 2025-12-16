# seed.py
from django.contrib.auth.models import User
from core.models import Perfil, Departamento, Sensor, Evento, Barrera

def run():
    print("=== Cargando seed de datos ===")

    # -------------------------
    # 1. USUARIOS
    # -------------------------

    print("Creando usuarios...")

    # Usuario Admin
    admin_user, created = User.objects.get_or_create(
        username="adminapi",
        defaults={"email": "admin@api.com"}
    )
    admin_user.set_password("admin123")
    admin_user.save()

    Perfil.objects.get_or_create(
        user=admin_user,
        rol="admin"
    )

    # Usuario Operador
    operador_user, created = User.objects.get_or_create(
        username="operador1",
        defaults={"email": "operador@api.com"}
    )
    operador_user.set_password("operador123")
    operador_user.save()

    Perfil.objects.get_or_create(
        user=operador_user,
        rol="operador"
    )

    # -------------------------
    # 2. DEPARTAMENTOS
    # -------------------------

    print("Creando departamentos...")

    d1, _ = Departamento.objects.get_or_create(nombre="Seguridad")
    d2, _ = Departamento.objects.get_or_create(nombre="Producción")
    d3, _ = Departamento.objects.get_or_create(nombre="Bodega")

    # -------------------------
    # 3. SENSORES RFID
    # -------------------------

    print("Creando sensores...")

    s1, _ = Sensor.objects.get_or_create(
        uid="RFID-001-A1",
        departamento=d1,
        estado="activo"
    )

    s2, _ = Sensor.objects.get_or_create(
        uid="RFID-002-B4",
        departamento=d2,
        estado="bloqueado"
    )

    s3, _ = Sensor.objects.get_or_create(
        uid="RFID-003-C8",
        departamento=d3,
        estado="inactivo"
    )

    # -------------------------
    # 4. EVENTOS DE ACCESO
    # -------------------------

    print("Creando eventos...")

    Evento.objects.get_or_create(sensor=s1, tipo="permitido")
    Evento.objects.get_or_create(sensor=s1, tipo="permitido")
    Evento.objects.get_or_create(sensor=s2, tipo="denegado")
    Evento.objects.get_or_create(sensor=s3, tipo="denegado")

    # -------------------------
    # 5. BARRERA
    # -------------------------

    print("Creando barrera...")
    Barrera.objects.get_or_create(estado="cerrada")

    print("=== Seed cargada exitosamente ===")
