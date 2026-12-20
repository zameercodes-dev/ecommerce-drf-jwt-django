from django.urls import path,include
from .import views
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register('product',views.productviews,basename='Product')

urlpatterns = [
    # path('product/<int:pk>/',views.productviews.as_view()),
    # path('product/',views.product.as_view()),

    path('order/<int:pk>/',views.orderviews),
    path('',include(router.urls))
]