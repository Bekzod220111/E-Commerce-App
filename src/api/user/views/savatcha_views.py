from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.shop.models import Savatcha
from api.user.serializers import savatcha_serializers

class SavatchaListAPIView(ListAPIView):
    queryset = Savatcha.objects.all()
    serializer_class = savatcha_serializers.SavatchaListSerializer

class SavatchaCreateAPIView(CreateAPIView):
    queryset = Savatcha.objects.all()
    serializer_class = savatcha_serializers.SavatchaListSerializer

class SavatchaUpdateAPIView(UpdateAPIView):
    queryset = Savatcha.objects.all()
    serializer_class = savatcha_serializers.SavatchaListSerializer

class SavatchaDeleteAPIView(DestroyAPIView):
    queryset = Savatcha.objects.all()
    serializer_class = savatcha_serializers.SavatchaListSerializer