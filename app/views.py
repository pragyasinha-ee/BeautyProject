from django.shortcuts import render, redirect
from .models import Service, Booking, Product, Branch


def home(request):
    return render(request, 'home.html')


def add_service(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        description = request.POST.get('description')

        Service.objects.create(
            name=name,
            price=price,
            description=description
        )
        return redirect('/services/')

    return render(request, 'add_service.html')


def services(request):
    data = Service.objects.all()
    return render(request, 'services.html', {'data': data})


def booking(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        service_id = request.POST.get('service')
        date = request.POST.get('date')

        service = Service.objects.get(id=service_id)

        Booking.objects.create(
            name=name,
            service=service,
            date=date
        )

        return redirect('/booking/')

    return render(request, 'booking.html')

def products(request):
    categories = {
        "Moisturizers": [
            {"name": "Re’equil Retinol Night Cream", "price": 450},
            {"name": "Pilgrim Hydra Glow Gel", "price": 350},
        ],
        "Face Wash": [
            {"name": "Cetaphil Cleanser", "price": 300},
            {"name": "Himalaya Neem Face Wash", "price": 180},
        ],
        "Serums": [
            {"name": "Minimalist Vitamin C", "price": 550},
            {"name": "Niacinamide Serum", "price": 600},
        ],
        "Hair Oil": [
            {"name": "Parachute Coconut Oil", "price": 200},
            {"name": "Indulekha Bringha Oil", "price": 450},
        ],
        "Shampoo": [
            {"name": "Loreal Total Repair", "price": 399},
            {"name": "Tresemme Shampoo", "price": 420},
        ],
        "Conditioner": [
            {"name": "Tresemme Conditioner", "price": 410},
        ],
        "Hair Styling": [
            {"name": "Livon Hair Serum", "price": 220},
            {"name": "BBlunt Anti Frizz Cream", "price": 350},
        ],
        "Foundation": [
            {"name": "Maybelline Fit Me", "price": 500},
        ],
        "Powder": [
            {"name": "Lakme Compact Powder", "price": 250},
        ],
        "Eyeshadow": [
            {"name": "Huda Beauty Palette", "price": 1200},
        ],
        "Kajal": [
            {"name": "Maybelline Kajal", "price": 180},
        ],
        "Lipstick": [
            {"name": "Sephora Lip Stain", "price": 900},
        ],
        "Lip Liner": [
            {"name": "Swiss Beauty Lip Liner", "price": 150},
        ],
        "Body Lotion": [
            {"name": "Dove Lotion", "price": 350},
        ],
        "Deodorant": [
            {"name": "Nivea Roll On", "price": 200},
        ],
        "Toothpaste": [
            {"name": "Colgate MaxFresh", "price": 120},
        ],
        "Sunscreen": [
            {"name": "Lotus Sunscreen", "price": 300},
        ],
        "Face Mask": [
            {"name": "Charcoal Face Mask", "price": 250},
        ],
        "Scrub": [
            {"name": "Apricot Scrub", "price": 200},
        ],
        "Body Wash": [
            {"name": "Nivea Body Wash", "price": 320},
        ],
        "Perfume": [
            {"name": "Fogg Perfume", "price": 500},
        ],
        "Nail Polish": [
            {"name": "Lakme Nail Color", "price": 180},
        ],
        "Makeup Remover": [
            {"name": "Garnier Micellar Water", "price": 250},
        ],
        "Hair Mask": [
            {"name": "L’Oreal Hair Mask", "price": 600},
        ],
        "Face Toner": [
            {"name": "Rose Water Toner", "price": 150},
        ],
    }

    return render(request, 'products.html', {'categories': categories})   
def branches(request):
    data = Branch.objects.all()
    return render(request, 'branches.html', {'data': data})


def buy_product(request, product_name):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        phone = request.POST.get('phone')

        Order.objects.create(
            product_name=product_name,
            customer_name=name,
            address=address,
            phone=phone
        )

        return render(request, 'success.html', {'product': product_name})

    return render(request, 'buy.html', {'product': product_name})



def book_service(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        service = request.POST.get('service')
        date = request.POST.get('date')
        phone = request.POST.get('phone')

        # Validation (important 🔥)
        if not name or not service or not date or not phone:
            return render(request, 'book.html', {'error': 'All fields are required'})

        # Save booking
        Booking.objects.create(
            name=name,
            service=service,
            date=date,
            phone=phone
        )

        return redirect('booking_success')

    return render(request, 'book.html')

def booking_success(request):
    return render(request, 'booking_success.html')    