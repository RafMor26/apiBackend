from django.db import models


class Datos(models.Model):
	"""Modelo de ejemplo para guardar lecturas/sensores.

	Campos:
	- timestamp: datetime cuando se creó la lectura
	- sensor: nombre/etiqueta del sensor
	- value: valor numérico medido
	- device_id: id opcional del dispositivo
	- active: indicador si la lectura/entrada está activa
	"""

	timestamp = models.DateTimeField(auto_now_add=True)
	sensor = models.CharField(max_length=100)
	value = models.FloatField()
	device_id = models.CharField(max_length=50, blank=True, null=True)
	active = models.BooleanField(default=True)

	class Meta:
		ordering = ["-timestamp"]

	def __str__(self):
		return f"{self.sensor} @ {self.timestamp:%Y-%m-%d %H:%M:%S} -> {self.value}"
