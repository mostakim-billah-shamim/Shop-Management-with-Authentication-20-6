from django.urls import path
from .views import *

urlpatterns = [
    
    path('', dashboardPage, name='dashboard'),


    path('registration/', RegPage, name='registration'),
    path('login/', LoginPage, name='login'),
    path('logout/', LogoutPage, name='logout'),

    path('add-category/', addCategoryPage, name='addCategory'),
    path('add-products/', addProductPage, name='addProduct'),
    path('edit-product/<str:id>/', ProductEditPage, name='editproduct'),
    path('del-product/<str:id>/', ProductDeletePage, name='delproduct'),


    path('view-order/<str:id>/', viewProductPage, name='vieworder'),
    path('order-list/', OrderlistPage, name='orderlist'),
    path('order-del/<str:id>/', OrderDeletePage, name='delorder'),
]