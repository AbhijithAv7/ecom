from django.urls import path
from .views import *

urlpatterns = [
    path('login/', loginpage, name='login'),
    path('register/',registerpage, name='register'),
    path('',homepage,name='home'),
    path('products/',product_list,name='products'),
    path('viewproducts/<int:id>',view_product ,name='view_products'),
    path('add/',add_product, name='add_product'),
    path('edit/<int:id>/',edit_product, name='edit_product'),
    path('delete/<int:id>/',delete_product, name='delete_product'),
    path('logout',logout_user,name='logout')
]