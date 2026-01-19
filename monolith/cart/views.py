from django.shortcuts import render, redirect

from accounts.models import Customer
from books.models import Book
from cart.models import Cart, Cart_Item


# Create your views here.


def add_to_cart(request, book_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('/login/')

    customer = Customer.objects.get(id=customer_id)
    book = Book.objects.get(id=book_id)

    cart, created = Cart.objects.get_or_create(customer=customer)

    cart_item, created = Cart_Item.objects.get_or_create(
        cart=cart,
        book=book
    )

    if not created:
        cart_item.quantity += 1
    cart_item.save()

    return redirect('/cart/')
def view_cart(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('/login/')

    customer = Customer.objects.get(id=customer_id)
    cart = Cart.objects.filter(customer=customer).first()

    cart_items = []
    total = 0

    if cart:
        cart_items = Cart_Item.objects.filter(cart=cart)
        for item in cart_items:
            total += item.book.price * item.quantity

    return render(request, 'cart/cart.html', {
        'cart_items': cart_items,
        'total': total
    })