from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from .models import *
from .forms import productForm
from django.contrib.auth.decorators import login_required

def homepage(request):
    return render(request,'home.html')

def loginpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")   
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

def registerpage(request):
    if request.method == "POST":
        username = request.POST.get("username")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        password = request.POST.get("password")

        
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Registration successful")
        return redirect("login")

    return render(request, "register.html")

@login_required
def product_list(request):
    products = Product.objects.all()
    return render(request, "products.html", {"products": products})


def view_product(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'viewproduct.html', {'product': product})

def add_product(request):
    form = productForm(request.POST)

    if form.is_valid():
        products = form.save()
        return redirect('view_products',products.id)

    return render(request, 'addproduct.html', {'form': form})


def edit_product(request, id):
    product = get_object_or_404(Product, id=id)
    form = productForm(request.POST or None, instance=product)

    if form.is_valid():
        form.save()
        return redirect('view_products')

    return render(request, 'addproduct.html', {'form': form})

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('products')

def logout_user(request):
    logout(request)
    return redirect('home')