from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, CategoryListAPIView,
                    CategoryDetailAPIView, SubCategoryDetailAPIView,
                    ProductListAPIView,
                    ProductDetailAPIView, RegisterView, LoginView, LogoutView,
                    ProductImageViewset, ReviewViewset,
                    CartViewset, CartItemViewset, SubCategoryListAPIView)


router = routers.SimpleRouter()
router.register(r'users', UserProfileViewSet)
router.register(r'images', ProductImageViewset)
router.register(r'review',  ReviewViewset)
router.register(r'cart', CartViewset)
router.register(r'cart_item', CartItemViewset)


urlpatterns = [
    path('', include(router.urls)),
    path('product/', ProductListAPIView.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='product_detail'),
    path('category/', CategoryListAPIView.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name ='category_detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory_list'),
    path('subcategory/<int:pk>', SubCategoryDetailAPIView.as_view(), name='subcategory_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]