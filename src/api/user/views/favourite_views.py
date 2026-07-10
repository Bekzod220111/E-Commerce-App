from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView, DestroyAPIView
from apps.shop.models import Favourite
from api.user.serializers import favourite_serializers

class FavouriteListAPIView(ListAPIView):
    queryset = Favourite.objects.all()
    serializer_class = favourite_serializers.FavouriteListSerializer

class FavouriteCreateAPIView(CreateAPIView):
    queryset = Favourite.objects.all()
    serializer_class = favourite_serializers.FavouriteListSerializer



class FavouriteUpdateAPIView(UpdateAPIView):
    queryset = Favourite.objects.all()
    serializer_class = favourite_serializers.FavouriteListSerializer

class FavouriteDeleteAPIView(DestroyAPIView):
    queryset = Favourite.objects.all()
    serializer_class = favourite_serializers.FavouriteListSerializer