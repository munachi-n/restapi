from rest_framework import serializers, viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import action

class ItemSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    in_stock = serializers.BooleanField()

class ItemViewSet(viewsets.ViewSet):
    permission_classes = [permissions.AllowAny]
    
    def list(self, request):
        items = [
            {'id': 1, 'name': 'Item 1', 'description': 'Description', 'price': 10.99, 'in_stock': True}
        ]
        return Response(items)
    
    def retrieve(self, request, pk=None):
        item = {'id': pk, 'name': 'Item', 'description': 'Description', 'price': 10.99, 'in_stock': True}
        return Response(item)
    
    def create(self, request):
        return Response({'id': 1, 'message': 'Created'}, status=201)
    
    def update(self, request, pk=None):
        return Response({'id': pk, 'message': 'Updated'})
    
    def destroy(self, request, pk=None):
        return Response(status=204)
