from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.shop.models import Product
from api.user.serializers import product_serializers

class ProductListAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = product_serializers.ProductListSerializer

class ProductCreateAPIView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = product_serializers.ProductListSerializer

class ProductUpdateAPIView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = product_serializers.ProductListSerializer

class ProductDeleteAPIView(DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = product_serializers.ProductListSerializer