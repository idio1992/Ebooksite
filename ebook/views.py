from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'index.html')

def checkout(request):
    name = request.GET.get("name")
    price = request.GET.get("price")
    img = request.GET.get("img")

    context = {
        "name": name,
        "price": price,
        "img": img,
    }
    return render(request, "checkout.html", context)

