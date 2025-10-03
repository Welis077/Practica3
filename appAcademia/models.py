from django.db import models


# Create your models here.
class Carrera(models.Model):
    nombre_carrera = models.CharField(max_length=100)
    cod_carrera = models.CharField(max_length=20)
    duracion_anios = models.IntegerField()
    is_active = models.BooleanField(default=True)
    facultad = models.ForeignKey('facultad', on_delete=models.CASCADE, related_name='carreras', null=True, blank=True)

    def __str__(self):
        return self.nombre_carrera

    class Meta:
        verbose_name = "Carrera"
        verbose_name_plural = "Carreras"
        ordering = ["nombre_carrera"]

class facultad(models.Model):
    nombre_facultad = models.CharField(max_length=100)
    cod_facultad = models.CharField(max_length=20)
    ubicacion = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    foto = models.ImageField(upload_to="fotos_facultad/", null=True, blank=True)

    def __str__(self):
        return self.nombre_facultad

    class Meta:
        verbose_name = "Facultad"
        verbose_name_plural = "Facultades"
        ordering = ["nombre_facultad"]

