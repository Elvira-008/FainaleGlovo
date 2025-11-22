from rest_framework import routers
from django.urls import include, path
from .views import (UserProfileListAPIView, UserProfileDetailAPIView,
                    CategoryListAPIView, CategoryDetailAPIView,
                    StoreListAPIView, StoreDetailAPIView,
                    OrderViewSet, CourierProductViewSet,
                    ReviewCreateAPIView, ReviewEditaAPIView,
                    OrderStatusListView, OrderStatusDetailView,
                    StoreViewSet, LoginView, LogoutView, RegisterView)

router = routers.SimpleRouter()
router.register(r'store_create', StoreViewSet)
router.register(r'order', OrderViewSet)
router.register(r'courier-Product', CourierProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('user/', UserProfileListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category_detail'),
    path('store/', StoreListAPIView.as_view(), name='store_list'),
    path('store/<int:pk>/', StoreDetailAPIView.as_view(), name='store_detail'),
    path('review/create/', ReviewCreateAPIView.as_view(), name='review_create'),
    path('review/create/<int:pk>', ReviewEditaAPIView.as_view(), name='review_edit'),
    path('order_status/', OrderStatusListView.as_view(), name='order_list'),
    path('order_status/<int:pk>', OrderStatusDetailView.as_view(), name='order_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout')



]