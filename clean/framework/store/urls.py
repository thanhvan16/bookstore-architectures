from django.urls import path
from .views import register, login, book_list, add_to_cart, view_cart

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('books/', book_list),
    path('cart/add/<int:book_id>/', add_to_cart),
    path('cart/', view_cart),

]
