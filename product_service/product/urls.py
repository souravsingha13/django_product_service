from django.urls import path
from .views import (
    ProductList,
    ProductDetail,
    ProductCreate,
    ProductUpdate,
    ProductDelete,
)

urlpatterns = [
    path("products/", ProductList.as_view(), name="product-list"),
    path("products/<int:id>/", ProductDetail.as_view(), name="product-detail"),
    path("products/create/", ProductCreate.as_view(), name="product-create"),
    path("products/<int:id>/update/", ProductUpdate.as_view(), name="product-update"),
    path("products/<int:id>/delete/", ProductDelete.as_view(), name="product-delete"),
]
