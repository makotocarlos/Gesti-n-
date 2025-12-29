from rest_framework import serializers
from .models import Trabajador


class TrabajadorSerializer(serializers.ModelSerializer):
    """Serializer básico para el modelo Trabajador (sin relaciones)"""

    nombre_completo = serializers.ReadOnlyField()
    edad = serializers.ReadOnlyField()

    class Meta:
        model = Trabajador
        fields = [
            'id',
            'numero',
            'tipo',
            'fecha_expedicion_cedula',
            'fecha_nacimiento',
            'primer_apellido',
            'segundo_apellido',
            'primer_nombre',
            'segundo_nombre',
            'nombre_completo',
            'edad',
            'fecha_creacion',
            'fecha_actualizacion'
        ]
        read_only_fields = ['id', 'fecha_creacion', 'fecha_actualizacion']


class TrabajadorDetalleSerializer(serializers.ModelSerializer):
    """Serializer completo con todas las relaciones del trabajador"""

    nombre_completo = serializers.ReadOnlyField()
    edad = serializers.ReadOnlyField()

    # Relación uno a uno con contratación
    contratacion = serializers.SerializerMethodField()

    class Meta:
        model = Trabajador
        fields = [
            'id',
            'numero',
            'tipo',
            'fecha_expedicion_cedula',
            'fecha_nacimiento',
            'primer_apellido',
            'segundo_apellido',
            'primer_nombre',
            'segundo_nombre',
            'nombre_completo',
            'edad',
            'contratacion',
            'fecha_creacion',
            'fecha_actualizacion'
        ]
        read_only_fields = ['id', 'fecha_creacion', 'fecha_actualizacion']

    def get_contratacion(self, obj):
        """Obtiene la contratación del trabajador (solo una)"""
        from contratacion.serializers import ContratacionListSerializer
        try:
            contratacion = obj.contratacion
            return ContratacionListSerializer(contratacion).data
        except:
            return None


class TrabajadorListSerializer(serializers.ModelSerializer):
    """Serializer simplificado para listado de trabajadores"""

    nombre_completo = serializers.ReadOnlyField()

    class Meta:
        model = Trabajador
        fields = [
            'id',
            'numero',
            'tipo',
            'nombre_completo',
            'fecha_nacimiento'
        ]
