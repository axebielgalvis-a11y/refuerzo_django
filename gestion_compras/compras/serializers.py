from rest_framework import serializers
from .models import Proveedor, Producto, OrdenCompra

class ProveedorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Proveedor
        fields = '__all__'

    def validate_nombre(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("El nombre debe tener mínimo 3 caracteres.")
        return value
    
class ProductoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Producto
        fields = '__all__'

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo.")
        return value
    
class OrdenCompraSerializer(serializers.ModelSerializer):

    class Meta:
        model = OrdenCompra
        fields = '__all__'
        read_only_fields = ['total', 'fecha']

    def validate(self, data):
        producto = data['producto']
        proveedor = data['proveedor']
        cantidad = data['cantidad']

        # Cantidad positiva
        if cantidad <= 0:
            raise serializers.ValidationError("La cantidad debe ser mayor a 0.")

        # Producto debe pertenecer al proveedor
        if producto.proveedor != proveedor:
            raise serializers.ValidationError(
                "El producto no pertenece al proveedor seleccionado."
            )

        # Stock suficiente
        if cantidad > producto.stock:
            raise serializers.ValidationError(
                f"Stock insuficiente. Disponible: {producto.stock}"
            )

        return data

    def create(self, validated_data):
        producto = validated_data['producto']
        cantidad = validated_data['cantidad']

        # Calcular total
        total = producto.precio * cantidad

        # Descontar stock
        producto.stock -= cantidad
        producto.save()

        # Crear orden
        orden = OrdenCompra.objects.create(
            total=total,
            **validated_data
        )

        return orden