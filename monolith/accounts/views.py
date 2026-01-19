from django.shortcuts import render,redirect

from accounts.models import Customer


# Create your views here.
def register(request):
    if request.method == "POST":
        Customer.objects.create(
            name=request.POST['name'],
            email = request.POST['email'],
            password = request.POST['password']
        )
        return redirect('login')
    return render(request, 'accounts/register.html')
def login(request):
    if request.method == "POST":
        customer = Customer.objects.filter(
            email = request.POST['email'],
            password = request.POST['password'],
        ).first()

        if customer:
            request.session['customer_id'] = customer.id
            return redirect('/book_list')
        else:
            return redirect('/login')
    return render(request, 'accounts/login.html')