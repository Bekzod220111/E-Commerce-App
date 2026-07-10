from rest_framework.serializers import ModelSerializer
from apps.shop.models import Buyurtma

class BuyurtmaListSerializer(ModelSerializer):

    class Meta:
        model = Buyurtma
        fields = '__all__'
