from django.contrib import admin
from django.urls import path
from django.conf import settings
from .import views


urlpatterns = [
    
    path('products/',views.product,name='product'),
    path('',views.homepage,name='homepage'),
    path('categories/',views.cateogry,name='cateogry'),
    path('dummy/',views.dummyViews,name='dummy'),
    path('cart/',views.cartViews,name='cart'),
    path('cartitems/',views.cartitemviews,name='cartitem'),
    path('orders/',views.orderviews,name='orders'),
    path('ordereditems/',views.orderedviews,name='items'),
    path('formpage/',views.home,name='formpage'),
    path('login/',views.login_views,name='login'),
    path('logout/',views.loggout_views,name='logout'),
    path('register/',views.registeruser,name='register'),
    path('add_product/',views.add_product,name='addproduct'),
    path('product_delete/<int:pk>/',views.delete_product,name='delete')
]
