from django.contrib import admin
from .models import *

# Register your models here.
class facultadAdmin(admin.ModelAdmin):
    list_display = ("nombre_facultad", "cod_facultad", "ubicacion", "is_active","foto")
    search_fields = ("nombre_facultad", "cod_facultad")
    list_filter = ("is_active",)
    list_editable = ("is_active",)

class CarreraAdmin(admin.ModelAdmin):
    list_display = ("nombre_carrera", "cod_carrera", "facultad", "duracion_anios", "is_active", "facultad")
    search_fields = ("nombre_carrera", "cod_carrera")
    autocomplete_fields = ("facultad",)
    list_filter = ("is_active", "facultad")
    list_editable = ("is_active",)

admin.site.register(facultad, facultadAdmin)
admin.site.register(Carrera, CarreraAdmin)