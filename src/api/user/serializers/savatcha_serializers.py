from rest_framework.serializers import ModelSerializer
from apps.shop.models import Savatcha

class SavatchaListSerializer(ModelSerializer):

    class Meta:
        model = Savatcha
        fields = '__all__'
