from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from interfaces.controllers.auth_controller import AuthController
from interfaces.controllers.book_controller import BookController
from interfaces.controllers.cart_controller import CartController


def register(request):
    if request.method == 'POST':
        try:
            AuthController().register(
                request.POST['name'],
                request.POST['email'],
                request.POST['password']
            )
            return redirect('/login/')
        except Exception as e:
            return render(request, 'store/register.html', {'error': str(e)})
    return render(request, 'store/register.html')


def login(request):
    if request.method == 'POST':
        try:
            user = AuthController().login(
                request.POST['email'],
                request.POST['password']
            )
            request.session['customer_id'] = user.id
            return redirect('/books/')
        except Exception as e:
            return render(request, 'store/login.html', {'error': str(e)})
    return render(request, 'store/login.html')





def book_list(request):
    books = BookController().list()
    return render(request, 'store/book_list.html', {
        'books': books
    })


def add_to_cart(request, book_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('/login/')

    CartController().add(
        customer_id=customer_id,
        book_id=book_id,
        quantity=1
    )
    return redirect('/cart/')


def view_cart(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('/login/')

    items = CartController().view(customer_id)
    return render(request, 'store/cart.html', {
        'items': items
    })