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
]