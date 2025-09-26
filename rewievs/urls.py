from django.urls import path
from rewievs import views

urlpatterns = [
    path("",views.product_list,name="product_list"),
    path("product/<int:pk>/",views.products_details,name="products_detail"),
]