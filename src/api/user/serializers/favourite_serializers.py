from rest_framework.serializers import ModelSerializer
from apps.shop.models import Favourite

class FavouriteListSerializer(ModelSerializer):

    class Meta:
        model = Favourite
        fields = '__all__'
