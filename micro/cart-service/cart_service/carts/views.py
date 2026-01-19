from django.shortcuts import render
import requests
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Cart, CartItem
from .serializers import CartSerializer
# Create your views here.

BOOK_SERVICE_URL = 'http://127.0.0.1:8002/api/books/'


@api_view(['POST'])
def add_to_cart(request):
    customer_id = request.data.get('customer_id')
    book_id = request.data.get('book_id')
    quantity = request.data.get('quantity')

    # # (Optional) kiểm tra book tồn tại
    # res = requests.get(f'{BOOK_SERVICE_URL}{book_id}/')
    # if res.status_code != 200:
    #     return Response({'error': 'Book not found'}, status=404)

    cart, _ = Cart.objects.get_or_create(customer_id=customer_id)

    CartItem.objects.create(
        cart=cart,
        book_id=book_id,
        quantity=quantity
    )

    return Response({'message': 'Added to cart'})


@api_view(['GET'])
def view_cart(request, customer_id):
    try:
        cart = Cart.objects.get(customer_id=customer_id)
        serializer = CartSerializer(cart)
        return Response(serializer.data)
    except Cart.DoesNotExist:
        return Response({'message': 'Cart is empty'})