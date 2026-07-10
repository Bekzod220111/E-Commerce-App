from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.shop.models import Buyurtma
from api.user.serializers import buyurtma_serializers

class BuyurtmaListAPIView(ListAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = buyurtma_serializers.BuyurtmaListSerializer

class BuyurtmaCreateAPIView(CreateAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = buyurtma_serializers.BuyurtmaListSerializer

class BuyurtmaUpdateAPIView(UpdateAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = buyurtma_serializers.BuyurtmaListSerializer

class BuyurtmaDeleteAPIView(DestroyAPIView):
    queryset = Buyurtma.objects.all()
    serializer_class = buyurtma_serializers.BuyurtmaListSerializer