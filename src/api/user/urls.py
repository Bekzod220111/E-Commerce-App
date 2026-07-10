from django.urls import include, path
from rest_framework.routers import DefaultRouter
from api.user.views.category_views import CategoryListAPIView, CategoryCreateAPIView, CategoryUpdateAPIView, CategoryDeleteAPIView
from api.user.views.buyurtma_views import  BuyurtmaListAPIView, BuyurtmaCreateAPIView, BuyurtmaUpdateAPIView, BuyurtmaDeleteAPIView
from api.user.views.favourite_views import FavouriteListAPIView, FavouriteCreateAPIView, FavouriteUpdateAPIView, FavouriteDeleteAPIView
from api.user.views.product_views import ProductListAPIView, ProductCreateAPIView, ProductUpdateAPIView, ProductDeleteAPIView
from api.user.views.savatcha_views import SavatchaListAPIView, SavatchaCreateAPIView, SavatchaUpdateAPIView, SavatchaDeleteAPIView

router = DefaultRouter()
router.include_root_view = False


urlpatterns = [
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),
    path('categories/create/', CategoryCreateAPIView.as_view(), name='category-create'),
    path('categories/update/<int:pk>/', CategoryUpdateAPIView.as_view(), name='category-update'),
    path('categories/delete/<int:pk>/', CategoryDeleteAPIView.as_view(), name='category-delete'),

    path('buyurtma/', BuyurtmaListAPIView.as_view(), name='buyurtma-list'),
    path('buyurtma/create/', BuyurtmaCreateAPIView.as_view(), name='Byurtma-create'),
    path('buyurtma/update/<int:pk>/', BuyurtmaUpdateAPIView.as_view(), name='buyurtma-update'),
    path('buyurtma/delete/<int:pk>/', BuyurtmaDeleteAPIView.as_view(), name='buyurtma-delete'),

    path('favourite/', FavouriteListAPIView.as_view(), name='favourite-list'),
    path('favourite/create/', FavouriteCreateAPIView.as_view(), name='favourite-create'),
    path('favourite/update/<int:pk>/', FavouriteUpdateAPIView.as_view(), name='favourite-update'),
    path('favourite/delete/<int:pk>/', FavouriteDeleteAPIView.as_view(), name='favourite-delete'),

    path('product/', ProductListAPIView.as_view(), name='product-list'),
    path('product/create/', ProductCreateAPIView.as_view(), name='product-create'),
    path('product/update/<int:pk>/', ProductUpdateAPIView.as_view(), name='product-update'),
    path('product/delete/<int:pk>/', ProductDeleteAPIView.as_view(), name='product-delete'),

    path('savatcha/', SavatchaListAPIView.as_view(), name='savatcha-list'),
    path('savatcha/create/', SavatchaCreateAPIView.as_view(), name='savatcha-create'),
    path('savatcha/update/<int:pk>/', SavatchaUpdateAPIView.as_view(), name='savatcha-update'),
    path('savatcha/delete/<int:pk>/', SavatchaDeleteAPIView.as_view(), name='savatcha-delete'),
    
    # path('', include(router.urls)),
    # path('restaurant/', RestaurantViewset.as_view({'get': 'list','post':'create'}), name='restaurant-detail'),
]