from django.shortcuts import redirect, render
from .models import Product, Category, Cart, User
from django.db.models import Q
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout

# Create your views here.

def home_page(request):
    q = request.GET.get('q') if request.GET.get('q') else ''
    products = Product.objects.filter( Q(title__icontains = q) | Q(describtion__icontains = q) )

    categories = Category.objects.all()
    c = request.GET.get("category")
    products = products.filter(category__id = c) if c != "all" and c else products

    context = {
        "products":products,
        "categories":categories,
        'c':c,
    }
    return render(request, "home.html", context)

def detail_page(request, pk):
    my_product = Product.objects.get(id=pk)

    if request.method == "POST":
        my_quantity = request.POST.get("quantity")

        if my_quantity:
            cart = Cart.objects.create(
                user = request.user,
                product = my_product,
                quantity = my_quantity
            )

    context = {
        "product":my_product,
    }
    return render(request, "detail.html", context)

@login_required
def profile_page(request):
    carts = request.user.carts.all()

    total_price = 0
    for cart in carts:
        total_price += cart.total

    context = {
        "t_price":total_price,
    }
    return render(request, "profile.html", context)

@login_required
def cart_page(request):
    carts = request.user.carts.all()

    total_price = 0
    for cart in carts:
        total_price += cart.total

    context = {
        "carts": carts,
        "t_price":total_price,
    }
    return render(request, "cart.html", context)

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Authenticate user
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("home_url")
        else:
            return render(request, "login.html", {"error": "Invalid credentials."})

    return render(request, "login.html")

def logout_command(request):
    logout(request)
    return redirect("home_url")

def sign_up_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confrim_password = request.POST.get("confirm_password")

        if password == confrim_password:
            user = User.objects.create(
                username=username,
                password=password,
            )
            user.set_password(password)
            user.save()
            return redirect("home_url")
        else:
            return render(request, "login.html", {"error": "Passwords do not match."})

    return render(request, "login.html")